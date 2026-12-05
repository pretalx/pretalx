 218 | @register(deploy=True)
 219 | def check_postgres_version_deploy(app_configs, **kwargs):
 220 |     if app_configs:
 221 |         return []
 222 |     return _postgres_version_messages()
