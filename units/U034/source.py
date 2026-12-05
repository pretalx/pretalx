  87 | def etag_cache_page(
  88 |     timeout,
  89 |     *,
  90 |     cache_alias=None,
  91 |     key_prefix=None,
  92 |     server_timeout=None,
  93 |     request=None,
  94 |     request_args=None,
  95 |     request_kwargs=None,
  96 |     handler=None,
  97 |     headers=None,
  98 | ):
  99 |     server_timeout = server_timeout or timeout
 100 |     requested_etag = get_requested_etag(request)
 101 |     if callable(key_prefix):
 102 |         key_prefix = key_prefix(request, *request_args, **request_kwargs)
 103 | 
 104 |     cache = caches[cache_alias or "default"]
 105 |     cache_key = get_cache_key(request, key_prefix, "GET", cache=cache_alias)
 106 |     etag_suffix = "_etag"
 107 |     current_etag = cache.get(f"{cache_key}{etag_suffix}") if cache_key else None
 108 | 
 109 |     if current_etag and requested_etag and current_etag != requested_etag:
 110 |         current_etag = None
 111 |     elif requested_etag and current_etag == requested_etag:
 112 |         return patched_response(HttpResponseNotModified(), timeout, headers=headers)
 113 | 
 114 |     if cache_key and (cached_response := cache.get(cache_key)):
 115 |         return patched_response(cached_response, timeout, headers=headers)
 116 | 
 117 |     response = cache_page(
 118 |         timeout=server_timeout, cache=cache_alias, key_prefix=key_prefix
 119 |     )(handler)(request, *request_args, **request_kwargs)
 120 |     if not should_cache(request, response):
 121 |         return patched_response(response, timeout, headers=headers)
 122 | 
 123 |     cache_key = cache_key or learn_cache_key(
 124 |         request, response, timeout, key_prefix, cache=cache_alias
 125 |     )
 126 | 
 127 |     if not current_etag:
 128 |         current_etag = get_etag(response)
 129 |         cache.set(f"{cache_key}{etag_suffix}", current_etag, timeout=server_timeout)
 130 | 
 131 |     # If an ETag was requested and we forgot about it, but now our response matches the
 132 |     # requested ETag, return 304
 133 |     if requested_etag and current_etag == requested_etag:
 134 |         return patched_response(HttpResponseNotModified(), timeout, headers=headers)
 135 | 
 136 |     response["ETag"] = f'"{current_etag}"'
 137 |     return patched_response(response, timeout, headers=headers)
