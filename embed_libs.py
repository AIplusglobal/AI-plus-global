import os
import re

html_path = "aipulse-global.html"
libs_dir = "libs"

print("Reading main HTML file...")
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# Load files
libs_content = {}
lib_files = {
    "tailwind": os.path.join(libs_dir, "tailwind.min.js"),
    "react": os.path.join(libs_dir, "react.production.min.js"),
    "react_dom": os.path.join(libs_dir, "react-dom.production.min.js"),
    "babel": os.path.join(libs_dir, "babel.min.js")
}

for name, path in lib_files.items():
    print(f"Reading {path}...")
    with open(path, "r", encoding="utf-8") as f:
        libs_content[name] = f.read()

# Locate the loader script block to replace using regex, but replace using string methods
loader_pattern = r'<script>\s*// Universal dependency loader[\s\S]*?</script>'
match = re.search(loader_pattern, html_content)

if not match:
    print("Could not find the loader script block in the HTML!")
    exit(1)

target_str = match.group(0)

embedded_scripts = f"""<script>
    // Embedded Tailwind CSS
    {libs_content['tailwind']}
  </script>
  <script>
    // Embedded React
    {libs_content['react']}
  </script>
  <script>
    // Embedded React DOM
    {libs_content['react_dom']}
  </script>
  <script>
    // Embedded Babel Standalone
    {libs_content['babel']}
  </script>"""

print("Embedding libraries into HTML content...")
new_html_content = html_content.replace(target_str, embedded_scripts)

print(f"Writing self-contained HTML to {html_path}...")
with open(html_path, "w", encoding="utf-8") as f:
    f.write(new_html_content)

print("Done! All libraries embedded successfully.")
