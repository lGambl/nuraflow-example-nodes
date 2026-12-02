# NuraFlow node package template

Copy this folder into its own GitHub repo (the files must be at the repo root), change the
manifest, and install it in NuraFlow from **Settings > Node Packages** by entering
`owner/repo` (or `owner/repo@tag` to pin a release).

```
nuraflow-package.json   manifest (required)
example_nodes/          the Python module named in the manifest
requirements.txt        extra Python dependencies (optional)
```

## Manifest

| Field | |
|---|---|
| `name` | Package id: lowercase letters, digits, hyphens. Node ids become `<name>.<ClassName>`. |
| `version`, `description` | Shown in the app. |
| `module` | Python package folder (or `<module>.py`) at the repo root. Must not clash with an existing module name; import its own files relatively (`from .x import y`) or by this name. |
| `aiPack` | `true` if the nodes import torch/whisper/etc. The package then loads only when the AI pack is installed. |

## Writing nodes

Subclass `lib.nodes._node_framework.BaseNode`, set `name`, `description`, `inputs` and
`outputs` (`NodeArg(NodeType.X, "label")`), implement `__call__(self, ctx, *inputs)`, and call
`framework.register_nodes([...], category="...")` at import time. Inputs can be a single value
or a list; files (video, audio, graphics) are paths, and new files should be written to
`ctx.create_temp_path(".mp4")`. The built-in nodes in `backend/lib/nodes/` are good references.

## Dependencies

`requirements.txt` is installed with uv into the package's own folder. The app's core libraries
(moviepy, numpy, pillow, opencv, pandas, openai, ...) are already importable, and their versions
are fixed by the app, so don't list them with different versions.

Installs pin the exact commit. To ship changes, push them and use **Update** in the app.
