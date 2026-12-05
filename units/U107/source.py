 185 |     def post(self, request, *args, **kwargs):
 186 |         try:
 187 |             data = json.loads(request.body)
 188 |             table_name = data.get("table_name")
 189 |             reset = data.get("reset", False)
 190 | 
 191 |             if not table_name:
 192 |                 return JsonResponse({"error": "table_name is required"}, status=400)
 193 | 
 194 |             preferences = request.user.get_event_preferences(request.event)
 195 | 
 196 |             if reset:
 197 |                 preferences.clear(f"tables.{table_name}.columns", commit=False)
 198 |                 preferences.clear(f"tables.{table_name}.ordering", commit=True)
 199 |             else:
 200 |                 columns = data.get("columns")
 201 |                 ordering = data.get("ordering")
 202 | 
 203 |                 if columns is not None:
 204 |                     if not isinstance(columns, list):
 205 |                         return JsonResponse(
 206 |                             {"error": "columns must be a list"}, status=400
 207 |                         )
 208 |                     preferences.set(
 209 |                         f"tables.{table_name}.columns", columns, commit=False
 210 |                     )
 211 | 
 212 |                 if ordering is not None:
 213 |                     if not isinstance(ordering, list):
 214 |                         return JsonResponse(
 215 |                             {"error": "ordering must be a list"}, status=400
 216 |                         )
 217 |                     if ordering:
 218 |                         preferences.set(
 219 |                             f"tables.{table_name}.ordering", ordering, commit=False
 220 |                         )
 221 |                     else:
 222 |                         preferences.clear(f"tables.{table_name}.ordering", commit=False)
 223 | 
 224 |                 preferences.save()
 225 | 
 226 |             return JsonResponse({"success": True})
 227 | 
 228 |         except json.JSONDecodeError:
 229 |             return JsonResponse({"error": "Invalid JSON"}, status=400)
 230 |         except (
 231 |             ValueError,
 232 |             KeyError,
 233 |             AttributeError,
 234 |         ) as e:  # pragma: no cover – defensive; preferences model validates inputs before this point
 235 |             return JsonResponse({"error": str(e)}, status=500)
