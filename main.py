# Import the Console class from the rich.console module
# This provides a powerful console interface with formatting capabilities
from rich.console import Console

# Check if this script is being run directly (not imported as a module)
if __name__ == '__main__':
    # Create a new Console instance to handle formatted output
    console = Console()
    
    # Print a formatted message with bold magenta text and an emoji
    # The [bold magenta] and [/bold magenta] tags apply Rich markup styling
    console.print("[bold magenta]Hello, world![/bold magenta] ✨")
    
    # Print multiple arguments: text with formatting, an emoji, and the locals() dictionary
    # The locals() function returns a dictionary of all local variables in the current scope
    console.print("Hello, [bold magenta]World[/bold magenta]!", ":vampire:", locals())
    
    # Print text with a style applied to the entire message
    # The style parameter applies formatting to all arguments
    console.print("Hello", "World!", style="bold red")
    
    # Print text with multiple inline formatting tags:
    # [bold cyan] makes text bold and cyan, [u] underlines, [i] italicises
    console.print("Where there is a [bold cyan]Will[/bold cyan] there [u]is[/u] a [i]way[/i].")

    # Using Rich Inspect to display object information
    # This allows you to inspect the contents and structure of an object
    # Create a sample list with two string items
    sample_list = ["item 1", "item 2"]
    # Import the inspect function from the rich module
    from rich import inspect
    # Call inspect with the list and methods=True to show available methods
    inspect(sample_list, methods=True)
