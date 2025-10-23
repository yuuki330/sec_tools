
import curses
import os

def get_tool_categories():
    """Gets the tool categories from the directory structure."""
    categories = [d for d in os.listdir('.') if os.path.isdir(d) and not d.startswith('.')]
    return categories

def get_tools_in_category(category):
    """Gets the tools in a given category."""
    tools = [t for t in os.listdir(category) if os.path.isdir(os.path.join(category, t))]
    return tools

def get_readme_content(category, tool):
    """Gets the content of the README.md file for a tool."""
    readme_path = os.path.join(category, tool, 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r') as f:
            return f.read()
    return "README.md not found."

def main(stdscr):
    """The main function for the TUI dashboard."""
    curses.curs_set(0)
    stdscr.clear()
    stdscr.refresh()

    categories = get_tool_categories()
    current_category_index = 0
    current_tool_index = 0
    current_view = 'categories'  # 'categories', 'tools', 'readme'

    while True:
        stdscr.clear()
        height, width = stdscr.getmaxyx()

        if current_view == 'categories':
            stdscr.addstr(0, 0, "Security Tools Dashboard - Categories")
            for i, category in enumerate(categories):
                if i == current_category_index:
                    stdscr.addstr(i + 2, 2, f"> {category}")
                else:
                    stdscr.addstr(i + 2, 2, f"  {category}")
        elif current_view == 'tools':
            category = categories[current_category_index]
            tools = get_tools_in_category(category)
            stdscr.addstr(0, 0, f"Tools in '{category}'")
            for i, tool in enumerate(tools):
                if i == current_tool_index:
                    stdscr.addstr(i + 2, 2, f"> {tool}")
                else:
                    stdscr.addstr(i + 2, 2, f"  {tool}")
        elif current_view == 'readme':
            category = categories[current_category_index]
            tool = get_tools_in_category(category)[current_tool_index]
            readme_content = get_readme_content(category, tool)
            stdscr.addstr(0, 0, f"README for {tool}")
            stdscr.addstr(2, 0, readme_content)


        key = stdscr.getch()

        if key == curses.KEY_UP:
            if current_view == 'categories':
                current_category_index = max(0, current_category_index - 1)
            elif current_view == 'tools':
                current_tool_index = max(0, current_tool_index - 1)
        elif key == curses.KEY_DOWN:
            if current_view == 'categories':
                current_category_index = min(len(categories) - 1, current_category_index + 1)
            elif current_view == 'tools':
                current_tool_index = min(len(get_tools_in_category(categories[current_category_index])) - 1, current_tool_index + 1)
        elif key == curses.KEY_RIGHT or key == ord('\n'):
            if current_view == 'categories':
                current_view = 'tools'
                current_tool_index = 0
            elif current_view == 'tools':
                current_view = 'readme'
        elif key == curses.KEY_LEFT:
            if current_view == 'tools':
                current_view = 'categories'
            elif current_view == 'readme':
                current_view = 'tools'
        elif key == ord('q'):
            break

if __name__ == '__main__':
    curses.wrapper(main)
