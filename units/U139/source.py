 628 |     @classonlymethod
 629 |     def get_url_pattern(cls, url_base, action):  # noqa: N805 -- classmethod alternative constructor
 630 |         if action == "list":
 631 |             return f"{url_base}/"
 632 |         if action == "create":
 633 |             return f"{url_base}/new/"
 634 |         url_base = f"{url_base}/<{cls.path_converter}:{cls.lookup_field}>"
 635 |         if action == "detail" or (action == "update" and cls.detail_is_update):
 636 |             return f"{url_base}/"
 637 |         if action == "update":
 638 |             return f"{url_base}/edit/"
 639 |         if action == "delete":
 640 |             return f"{url_base}/delete/"
