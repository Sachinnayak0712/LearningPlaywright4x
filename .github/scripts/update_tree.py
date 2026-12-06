
import re
from pathlib import Path

IGNORE = {
    ".git",
    ".github",
    "node_modules",
    ".vscode",
    ".idea",
    "__pycache__",
    ".DS_Store",
    "venv",
    ".venv",
    "dist",
    "build",
}

def generate_tree(current_dir: Path, root_dir: Path, depth: int = 0) -> str:
    output = ""
    items = [p for p in current_dir.iterdir() if p.name not in IGNORE]
    items.sort(key=lambda p: (not p.is_dir(), p.name.lower()))
    indent = "  " * depth

    for item in items:
        rel_path = f"./{item.relative_to(root_dir).as_posix()}"
        if item.is_dir():
            output += f"{indent}* 📂 **[{item.name}/]({rel_path}/)**\n"
            output += generate_tree(item, root_dir, depth + 1)
        else:
            output += f"{indent}* 📄 [{item.name}]({rel_path})\n"

    return output

def update_readme():
    root = Path.cwd()
    readme_path = root / "README.md"

    if not readme_path.exists():
        print("README.md not found!")
        return

    tree_markdown = f"<!-- TREE_START -->\n## 📁 Project Structure\n\n{generate_tree(root, root)}<!-- TREE_END -->"
    content = readme_path.read_text(encoding="utf-8")

    pattern = re.compile(r"<!-- TREE_START -->.*?<!-- TREE_END -->", re.DOTALL)
    if pattern.search(content):
        updated_content = pattern.sub(tree_markdown, content)
    else:
        # Appends to the bottom if markers were forgotten
        updated_content = content + "\n\n" + tree_markdown

    if updated_content != content:
        readme_path.write_text(updated_content, encoding="utf-8")
        print("README.md updated successfully.")
    else:
        print("No structure changes detected.")

if __name__ == "__main__":
    update_readme()