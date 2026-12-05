 181 |     def delete(self, *args, log_kwargs=None, skip_log=False, **kwargs):
 182 |         parent = self.log_parent
 183 |         result = super().delete(*args, **kwargs)
 184 |         if (
 185 |             not skip_log
 186 |             and parent
 187 |             and getattr(parent, "log_action", None)
 188 |             and self.log_prefix
 189 |         ):
 190 |             log_kwargs = log_kwargs or {}
 191 |             parent.log_action(f"{self.log_prefix}.delete", **log_kwargs)
 192 |         return result
