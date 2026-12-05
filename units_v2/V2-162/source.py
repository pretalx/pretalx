  27 | def conditional_cache_page(
  28 |     timeout,
  29 |     *,
  30 |     cache=None,
  31 |     key_prefix=None,
  32 |     condition=None,
  33 |     server_timeout=None,
  34 |     headers=None,
  35 | ):
  36 |     """This decorator wraps Django's cache_page decorator, and adds some features:
  37 | 
  38 |     - The option to skip caching entirely based on a condition.
  39 |       If the condition function returns False, the page will not be cached at all.
  40 |     - Allow the response to be cached for a different amount of time on the server
  41 |       than we tell to the client (useful because we can invalidate the cache).
  42 |     - Calculate an ETag based on the response content, and cache it along with the
  43 |       cached response. If an ETag is requested, but not found in the cache, the
  44 |       response will be recalculated and cached with the ETag.
  45 |     """
  46 | 
  47 |     def decorator(func):
  48 |         def wrapper(request, *args, **kwargs):
  49 |             if request.method != "GET":
  50 |                 return func(request, *args, **kwargs)
  51 |             if condition and not condition(request, *args, **kwargs):
  52 |                 return func(request, *args, **kwargs)
  53 | 
  54 |             return etag_cache_page(
  55 |                 timeout,
  56 |                 cache_alias=cache,
  57 |                 key_prefix=key_prefix,
  58 |                 server_timeout=server_timeout,
  59 |                 request=request,
  60 |                 request_args=args,
  61 |                 request_kwargs=kwargs,
  62 |                 handler=func,
  63 |                 headers=headers,
  64 |             )
  65 | 
  66 |         return wrapper
  67 | 
  68 |     return decorator
