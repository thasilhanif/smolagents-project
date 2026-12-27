import datetime
import os

import pytz
from smolagents import CodeAgent, GradioUI, InferenceClientModel, tool


# Example extension point for experimenting with custom tools.
@tool
def my_custom_tool(arg1: str, arg2: int) -> str:
    """A tool that does nothing yet.
    Args:
        arg1: the first argument
        arg2: the second argument
    """
    return "What magic will you build ?"


@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """A tool that fetches the current local time in a specified timezone.
    Args:
        timezone: A string representing a valid timezone (e.g., 'America/New_York').
    """
    try:
        tz = pytz.timezone(timezone)
        local_time = datetime.datetime.now(tz).strftime("%Y-%m-%d %H:%M:%S")
        return f"The current local time in {timezone} is: {local_time}"
    except pytz.UnknownTimeZoneError:
        return f"Unknown timezone: {timezone}"


def main():
    token = os.getenv("HF_TOKEN", "").strip()
    if not token or token in {"HF_TOKEN", "YOUR_HF_TOKEN_HERE"}:
        raise SystemExit("Set HF_TOKEN to your Hugging Face token before running.")

    model = InferenceClientModel(
        model_id="Qwen/Qwen2.5-Coder-32B-Instruct",
        max_tokens=2096,
        temperature=0.5,
        token=token,
    )

    # CodeAgent includes its own final-answer tool. Register the timezone tool
    # here; the placeholder custom tool is left only as an example.
    agent = CodeAgent(
        model=model,
        tools=[get_current_time_in_timezone],
        max_steps=6,
        verbosity_level=1,
    )

    GradioUI(agent).launch(share=False)


if __name__ == "__main__":
    main()
