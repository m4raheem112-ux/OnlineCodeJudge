
import base64
import docker
import traceback

from problems.models import TestCase


RUNNER_IMAGE = "onlinecodejudge-runner"
RUNNER_USER = "65534:65534"
OUTPUT_LIMIT = 524288
CHUNK_SIZE = 48000


def write_file(container, path, content):
    encoded = base64.b64encode(
        content.encode("utf-8")
    ).decode("ascii")

    chunks = [
        encoded[i:i + CHUNK_SIZE]
        for i in range(0, len(encoded), CHUNK_SIZE)
    ]

    if not chunks:
        chunks = [""]

    writer = (
        "import base64,sys; "
        "p,m,s=sys.argv[1:]; "
        "open(p,m).write(base64.b64decode(s))"
    )

    for index, chunk in enumerate(chunks):
        mode = "wb" if index == 0 else "ab"

        result = container.exec_run(
            ["python", "-c", writer, path, mode, chunk],
            user=RUNNER_USER,
        )

        if result.exit_code != 0:
            raise RuntimeError(f"Could not write file: {path}")


def set_verdict(submission, verdict):
    submission.verdict = verdict
    submission.save(update_fields=["verdict"])


def execute_submission(submission):
    set_verdict(submission, "RUNNING")
    container = None

    try:
        client = docker.from_env()
        problem = submission.problem

        memory = max(64, min(problem.memory_limit, 512))
        time_limit = max(1, min(problem.time_limit, 10))

        container = client.containers.create(
            image=RUNNER_IMAGE,
            command=["sh", "-c", "sleep 3600"],
            user=RUNNER_USER,
            network_disabled=True,
            read_only=True,
            tmpfs={
               "/tmp": "rw,exec,nosuid,nodev,size=128m,mode=1777"
            },
            mem_limit=f"{memory}m",
            nano_cpus=1000000000,
            pids_limit=64,
            cap_drop=["ALL"],
            security_opt=["no-new-privileges:true"],
        )

        container.start()

        if submission.language == "PYTHON":
            source_file = "/tmp/main.py"
            compile_command = None
            run_command = "python /tmp/main.py"

        elif submission.language == "CPP":
            source_file = "/tmp/main.cpp"
            compile_command = (
                "g++ /tmp/main.cpp -O2 -std=c++17 -o /tmp/main"
            )
            run_command = "/tmp/main"

        elif submission.language == "JAVA":
            source_file = "/tmp/Main.java"
            compile_command = "javac /tmp/Main.java"
            run_command = "java -cp /tmp Main"

        else:
            raise ValueError("Unsupported language")

        write_file(container, source_file, submission.source_code)

        if compile_command:
            result = container.exec_run(
                ["sh", "-lc", compile_command],
                user=RUNNER_USER,
                demux=True,
            )

            if result.exit_code != 0:
                error = (
                    (result.output[1] or b"").decode(
                        "utf-8", errors="replace"
                    )
                )

                print("COMPILATION ERROR:", error, flush=True)
                set_verdict(submission, "COMPILE_ERROR")
                return

        test_cases = TestCase.objects.filter(
            problem=problem
        ).order_by("id")

        if not test_cases.exists():
            raise ValueError("No test cases found")

        for test_case in test_cases:

            write_file(
                container,
                "/tmp/input.txt",
                test_case.input_data
            )

            script = (
                "ulimit -f 1024; "
                f"timeout -k 1s {time_limit}s {run_command} "
                "< /tmp/input.txt > /tmp/output.txt "
                "2> /tmp/error.txt; "
                "rc=$?; echo $rc"
            )

            result = container.exec_run(
                ["sh", "-lc", script],
                user=RUNNER_USER,
                demux=True,
            )

            if result.exit_code != 0:
                error = (
                    (result.output[1] or b"").decode(
                        "utf-8", errors="replace"
                    )
                )
                print("RUNNER EXEC ERROR:", error, flush=True)
                set_verdict(submission, "RUNTIME_ERROR")
                return

            rc_output = (
                (result.output[0] or b"").decode(
                    "utf-8", errors="replace"
                ).strip()
            )

            try:
                program_exit_code = int(
                    rc_output.splitlines()[-1]
                )
            except (ValueError, IndexError):
                print("INVALID EXIT CODE:", repr(rc_output), flush=True)
                set_verdict(submission, "RUNTIME_ERROR")
                return

            if program_exit_code in (124, 137):
                set_verdict(submission, "TIME_LIMIT")
                return

            if program_exit_code != 0:
                error_result = container.exec_run(
                    ["sh", "-lc", "cat /tmp/error.txt"],
                    user=RUNNER_USER,
                )

                error_message = (
                    (error_result.output or b"").decode(
                        "utf-8", errors="replace"
                    )
                )

                print(
                    "PROGRAM EXIT CODE:",
                    program_exit_code,
                    flush=True
                )
                print(
                    "PROGRAM STDERR:",
                    error_message,
                    flush=True
                )

                set_verdict(submission, "RUNTIME_ERROR")
                return

            output_result = container.exec_run(
                [
                    "sh",
                    "-lc",
                    f"head -c {OUTPUT_LIMIT + 1} /tmp/output.txt"
                ],
                user=RUNNER_USER,
            )

            actual_bytes = output_result.output or b""

            if len(actual_bytes) > OUTPUT_LIMIT:
                set_verdict(submission, "INTERNAL_ERROR")
                return

            actual = actual_bytes.decode(
                "utf-8", errors="replace"
            ).strip()

            expected = test_case.expected_output.strip()

            if actual != expected:
                set_verdict(submission, "WRONG_ANSWER")
                return

        set_verdict(submission, "ACCEPTED")

    except Exception as e:
        print("JUDGE ENGINE ERROR:", repr(e), flush=True)
        traceback.print_exc()
        set_verdict(submission, "INTERNAL_ERROR")

    finally:
        if container:
            try:
                container.remove(force=True)
            except Exception as e:
                print("CONTAINER CLEANUP ERROR:", repr(e), flush=True)
