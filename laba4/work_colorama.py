def colored_output():
    from colorama import Fore, Style, init
    init()
    return f"{Fore.YELLOW}Жовтий текст{Style.RESET_ALL} і звичайний далі"