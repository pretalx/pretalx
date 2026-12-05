  38 |     @extend_schema(
  39 |         operation_id="File upload",
  40 |         description="Upload a file (image, PDF or office document) for temporary "
  41 |         "storage. Allowed file types match the web interface: images (PNG, JPEG, "
  42 |         "GIF, WebP), PDF, office documents (DOC, DOCX, XLS, XLSX, PPT, PPTX, ODT, "
  43 |         "ODS, ODP, RTF, TXT, CSV), and ZIP archives.",
  44 |         request={
  45 |             "multipart/form-data": {
  46 |                 "type": "object",
  47 |                 "properties": {"file": {"type": "string", "format": "binary"}},
  48 |             }
  49 |         },
  50 |         responses={
  51 |             201: FileResponseSerializer,
  52 |             400: {"type": "object", "description": "Validation error"},
  53 |         },
  54 |         tags=["file-uploads"],
  55 |     )
  56 |     def post(self, request):
  57 |         if not request.auth.has_any_write_permission():
  58 |             raise PermissionDenied
  59 |         file_obj = request.data.get("file")
  60 |         if not file_obj:
  61 |             raise ValidationError("No file has been submitted.")
  62 |         if file_obj.size > settings.FILE_UPLOAD_DEFAULT_LIMIT:
  63 |             raise ValidationError(str(SizeFileInput.get_size_warning()))
  64 |         # ignore e.g. "; charset=…"
  65 |         content_type = file_obj.content_type.split(";")[0].strip().lower()
  66 |         if not (allowed_extensions := self.allowed_types.get(content_type)):
  67 |             raise ValidationError("Content type is not allowed.")
  68 |         if not any(file_obj.name.lower().endswith(ext) for ext in allowed_extensions):
  69 |             raise ValidationError(
  70 |                 f'File name "{file_obj.name}" has an invalid extension for type "{content_type}"'
  71 |             )
  72 | 
  73 |         if content_type in IMAGE_UPLOAD_TYPES:
  74 |             try:
  75 |                 validate_image(file_obj)
  76 |             except DjangoValidationError as e:
  77 |                 raise ValidationError(e.message) from None
  78 | 
  79 |         cf = CachedFile.objects.create(
  80 |             expires=now() + dt.timedelta(days=1),
  81 |             timestamp=now(),
  82 |             filename=file_obj.name,
  83 |             content_type=content_type,
  84 |             session_key=f"api-upload-{request.auth.token}",
  85 |         )
  86 |         cf.file.save(file_obj.name, file_obj, save=False)
  87 |         cf.save(update_fields=("file",))
  88 |         return Response({"id": f"file:{cf.pk}"}, status=201)
