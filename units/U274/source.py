  27 | def generate_script_tag(path, attrs):
  28 |     all_attrs = " ".join(f'{key}="{value}"' for key, value in attrs.items())
  29 |     if settings.VITE_DEV_MODE:
  30 |         src = urljoin(settings.VITE_DEV_SERVER, path)
  31 |     else:
  32 |         src = urljoin(settings.STATIC_URL, path)
  33 |     return f'<script {all_attrs} src="{src}"></script>'
