from rich.console import Console
from rich.text import Text
from rich import print as rprint


def colorful_hello_world():
    """Display a colorful hello world message using rich library."""
    console = Console()

    # Create a colorful text object
    hello_text = Text("Hello, World!", style="bold magenta")
    hello_text.highlight_words(["Hello"], "bold yellow")
    hello_text.highlight_words(["World"], "bold cyan")

    console.print(hello_text)


def main():
    # Display colorful hello world
    colorful_hello_world()

    # Get user's name
    console = Console()
    console.print("What's your name?", style="bold green")
    user_name = input()

    # Display personalized greeting using rich
    if user_name.strip():
        greeting = Text(f"Nice to meet you, {user_name}!", style="bold underline blue")
        rprint(greeting)
    else:
        greeting = Text("Nice to meet you!", style="bold underline blue")
        rprint(greeting)


if __name__ == "__main__":
    main()
