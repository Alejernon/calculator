# Calculator

A Python 3 calculator used from the Terminal, built step by step in SCCM4910.

## What it will do
Add, subtract, multiply and divide two numbers; display the result.
It will handle batch operations using CSV files, and test automatically using pytest and GitHub actions.
## Acceptance criteria
My extension should allow the user to process a series of calculations (on both positive and negative numbers) included within a file.
It should also be able to validate inputs, including those that are surrounded by whitespace.
Additionally, it should be able to handle errors. unknown operators, invalid numbers, and divisions by zero should be detected and handled while also allowing the processing of CSV files to continue if an error does occur.
For the outputs, it should return the results of the calculation, and an error code that can be understood by the user if something does go wrong.
## Required software & versions
Python: 3.12.3 (module environment)
	3.11 (container)
Podman: 4.9.3
Operating system: Ubuntu Linux
Testing framework: pytest
## Setup instructions
run git clone https://github.com/Alejernon/calculator.git
run cd calculator 
to install any dependencies, run python3 -m pip install -r requirements-dev.txt

## Test & batch commands
for pytest, run ./scripts/check.sh

to test with the regular batch, run python3 batch_runner.py data/normal.csv normal_out.csv
to test with the mixed batch, run python3 batch_runner.py data/normal.csv mixed_out.csv
expect the summary for normal to have 6 successes and 0 failures. Expect the summary for mixed to have 4 successes and 4 failures.

## Hook setup
Run the following commands:
git config core.hooksPath hooks
chmod +x hooks/pre-commit
chmod +x scripts/check.sh

## Container run & smoke test
Run the following commands:
podman build -t calculator:1.0.0 .
podman run --rm -v "$PWD:/output" calculator:1.0.0 python3 batch_runner.py data/normal.csv /output/normal_container.csv
podman run --rm -v "$PWD:/output" calculator:1.0.0 python3 batch_runner.py data/mixed.csv /output/mixed_container.csv

the smoke test will run the following 3 commands:
add,6,7
multiply,4,5
divide,10,2

the input file will be in smokeStuff/smoke.csv and the expected result is stored in smokeStuff/smoke.expected.csv
## How to run the calculator
Run: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

Sample test: Run chmod +x run.sh, then ./run.sh. Enter 6, *, 7; 
expect Result: 42.0. 
Stop this test using Ctrl+C. The calculator may print KeyboardInterrupt.

Sample test: Activate the supplied SCCM4910 virtual environment using source /opt/python-venv/sccm-4910/bin/activate.
Then, run chmod +x check.sh followed by ./check.sh and immediately after this run echo $?
expected result: Five passing tests, the success message from ./check.sh and exit status 0 from echo $? 
If exit status is 1, some tests have failed. If exit status is 5, no tests were collected


## Release notes

Version: cw-v1.0.0

-Implemented batch calculations for the four arithmetic functions
-Added input validation and error handling
-Added tests in pytest for the calculator
-Created a check script and a pre-commit hook
-Added container support using Podman
-Integrated automated testing, image building and smoke testing into GitHub actions.

## Acknowledgements
The original calculator function was made using a fork, modified using instructions from weeks 1-10 of the DevOps calculator lab tasks

Microsoft Copilot was used to explain some of the coursework requirements in more detail, to aid with debugging if I struggled to find the error by myself (and I was not able to ask others for assistance), and for some clarification regarding Docker.
