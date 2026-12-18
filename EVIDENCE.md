# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: aa638754f7ef5b01ad3a1c0d66a89c567ba41fdb
- Reused lab files, tests and examples: I have reused calculator.py, test_calculator.py, check.sh and README.md at the time of writing.
- Feature branch and PR: the branch name is coursework. PR pending.
- Self-review: Pending step 4

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R2, test_calculator.py [R number, test file/function]
- Expected result and actual failure: The expected result was to print "RESET", which would return the calculator to its initial state. However, due to the function not being present, and due to python's dynamic handling of variables, AC was calculated on as if it was a regular number, which would cause a TypeError 
- Before/fix commits: Before- 4c2c2a4. Fix commit- 82692af
- Failing/passing local runs: python3 -m pytest -v would produce the outcome "TypeERRor: unsupported operand type(s) for +: 'int' and 'str". saved in evidence/local-before.txt [commands, outcomes and saved log paths]
- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
- CI diagnosis: The code failed because AC was not defined, creating a TypeError. [event, runner, job, failed step and useful log message]
- Cause and implementation fix: added an if statement in the execution functions so that the calculation will not be performed if AC is entered.

## 3. Repeatable checks and local hook

- Common check script: I have used the path scripts/check.sh
-			I have used the invocation ./scripts/check.sh
-			It has been used in my local pre-commit hook and in the GitHub Actions CI workflow
- Prerequisites and hook installation: I created hooks/pre-commit. This file contained:
-					#!/bin/sh
-					./scripts/check.sh

-					This file was enabled with: "git config core.hooksPath hooks" and made executable with: "chmod +x hooks/pre-commit" 					
- Blocked commit attempt: The blocked attempt modified the function test_add to: "assert (2,3)==99999".the hook executed check.sh in scripts. pytest reported 13 tests passed and 1 failed, so the commit was rejected. the commit hash was 672af56 
- Permitted commit after the fix: The permitted attempt restored test_add to its original state before the blocked commit attempt. when the hook ran scripts/check.sh all 14 tests passed, so the commit was allowed. the hash for this commit is 8e23036
- Hook limitations and independent CI checks: the limitation of the hook is that it can be bypassed using "git commit -n" which is shorthand for no-verify. CI checks are still needed because they run directly on GitHub, even if the hook is bypassed.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: I used the commands:
- python3 batch_runner.py data/normal.csv normal_out.csv
- python3 batch_runner.py data/mixed.csv mixed_out.csv
- the outputs were that for normal all 6 succeeded and for mixed 4 succeeded and 4 failed. results were stored in normal_out.csv and mixed_out.csv
- Container build/run commands and image tag: image tag: calculator:1.0.0
- I used the build command podman build -t calculator:1.0.0 .
- I used the run commands podman run --rm -v "$PWD:/output" calculator:1.0.0 python3 batch_runner.py data/normal.csv /output/normal_container.csv
- as well as podman run --rm -v "$PWD:/output" calculator:1.0.0 python3 batch_runner.py data/mixed.csv /output/mixed_container.csv
- Input/output transfer: 
- Mixed-run interpretation: the mixed-run had an even split of 4 successes and 4 errors. one of these errors was INVALID_NUMBER. running into errors did not stop processing the batch after they occured.
- Python version and Docker environment: the python version was 3.12.3 and the podman version was 4.9.3. the operating system was Ubuntu Linux (x86_64). the container base image was docker.io/library/python:3.11-slim. the container working directory was /app. The application was packaged using a Dockerfile and executed using Podman.

## 5. Container checks in CI during development

- Checked-out source commit and CI run: The commit hash is 409c63f. The URL for the CI run is . The Evidence can be found in .
- Test gate, image build and smoke-test outcomes: The test gate ran check.sh within the folder scripts within calculator, which succeeded. The image build ran docker build -t calculator:ci ,which succeeded. The Smoke test went into the scripts file and ran smock-check.sh, which passed.
- Smoke fixture and expected-output check: The smoke test takes inputs using smokeStuff/smoke.csv, then runs the check script scripts/smoke-check.sh to see how it compares to the expected output smokeStuff/smoke.expected.csv
- Three calculations take place during the tests. Addition is tested by seeing if 6 + 7 = 13. Multiplication is tested by seeing if 4 * 5 = 20. Division is tested by seeing if 10 / 2 = 5.
- Failure handling: The workflow runs the test script before the container image is built, and the image will not be built if pytest fails.
- If the build is successful, the smoke-check script compares the output to the expected CSV file. If the container fails, the output file is missing, or there is a difference between the CSV files, the smoke check will not return exit code 0 so CI will fail.

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
