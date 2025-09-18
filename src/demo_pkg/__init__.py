from rich import print


def hello(name: str) -> str:
    msg = f"[bold green]Hello, {name}![/]"
    print(msg)
    return msg
