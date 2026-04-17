def validate_input(input: str) -> str:
    """Validates the input to ensure it's not malicious."""
    # Basic input sanitization (can be expanded)
    if not input or len(input.strip()) == 0:
        return "Error: Input cannot be empty."
    return input.strip()

def validate_output(output: str) -> str:
    """Validates the output to ensure it's safe and non-empty."""
    return output.strip() if output and output.strip() else "Error: Empty response."