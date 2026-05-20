import json
import os
import re
import sys


class EulerSolution:
    def __init__(self, question_number, answer):
        self.question = question_number
        self.answer = answer

    def __str__(self) -> str:
        return f"Question: {self.question}, Answer: {self.answer}"


class EulerSolutionEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, EulerSolution):
            return obj.__dict__
        return super().default(obj)


def read_in_solutions_md():
    # Get path to the solutions file
    file_dir = os.path.dirname(os.path.abspath(__file__))
    solutions_path = os.path.normpath(
        os.path.join(file_dir, "..", "solutions", "solutions.md")
    )

    if not os.path.exists(solutions_path):
        handle_error("solutions.md file not found.")

    # Open the file path
    file = open(solutions_path, "r")
    file_content = file.read()

    # Close the file
    file.close()

    # Return tje file content
    return file_content


def parse_solutions_file(file_content):
    if not file_content or file_content == "":
        handle_error("solutions.md is empty.")

    parsed_file = file_content.split("\n")

    solution_regex = r"^[0-9]{1,3}\..+$"

    fitlered_solutions = [
        item for item in parsed_file if re.search(solution_regex, item)
    ]

    questions = []
    solution_group_regex = r"([0-9]+)\.\s(.+)"

    for solution in fitlered_solutions:
        parsed_solution = re.search(solution_group_regex, solution)

        # Parsing the question into separate groups and create an EulerSolution instance
        question_number = parsed_solution.group(1)
        answer = parsed_solution.group(2)

        euler_solution = EulerSolution(question_number, answer)

        # Add to the question array
        questions.append(euler_solution)

    return questions


def generate_solutions_json(euler_solutions):
    file_dir = os.path.dirname(os.path.abspath(__file__))
    solutions_json_file = os.path.normpath(
        os.path.join(file_dir, "..", "solutions", "solutions.json")
    )

    with open(solutions_json_file, "w") as file:
        json.dump(euler_solutions, file, cls=EulerSolutionEncoder, indent=4)


def handle_error(error_message):
    print(f"[ERROR]: {error_message}")
    sys.exit(1)


def main():
    file_content = read_in_solutions_md()
    euler_solutions = parse_solutions_file(file_content)

    for solution in euler_solutions:
        print(solution)

    generate_solutions_json(euler_solutions)


if __name__ == "__main__":
    main()
