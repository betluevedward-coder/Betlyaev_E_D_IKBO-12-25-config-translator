"""Main entry point for the configuration translator."""
import sys
import argparse
from lark.exceptions import UnexpectedInput
from .parser import parse_code
from .evaluator import Evaluator
from .converter import to_xml


def process_file(input_path: str, output_path: str) -> None:
    """Reads config, translates it, and writes XML."""
    try:
        with open(input_path, "r", encoding="utf-8") as file:
            source = file.read()

        ast = parse_code(source)
        evaluator = Evaluator()
        variables = evaluator.evaluate(ast)
        xml_output = to_xml(variables)

        with open(output_path, "w", encoding="utf-8") as file:
            file.write(xml_output)
        print(f"Successfully converted {input_path} to {output_path}")

    except FileNotFoundError as err:
        print(f"File error: {err}", file=sys.stderr)
        sys.exit(1)
    except UnexpectedInput as err:
        print(f"Syntax error in config: {err}", file=sys.stderr)
        sys.exit(1)
    except Exception as err:
        print(f"Unexpected error: {err}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    """Parses CLI arguments and runs translation."""
    parser = argparse.ArgumentParser(description="Config to XML Translator")
    parser.add_argument("--input", required=True, help="Input file path")
    parser.add_argument("--output", required=True, help="Output file path")
    args = parser.parse_args()

    process_file(args.input, args.output)


if __name__ == "__main__":
    main()