 383 |     def get_context_data(self, **kwargs):
 384 |         result = super().get_context_data(**kwargs)
 385 | 
 386 |         if "form" in result:
 387 |             result["formset"] = self.formset
 388 | 
 389 |         if self.action == "list":
 390 |             result["tablist"] = {
 391 |                 slug: QUESTION_TARGET_LABELS[slug] for slug in self.list_target_slugs
 392 |             }
 393 |             result["tables"] = self.target_tables
 394 |             if self.has_create_permission:
 395 |                 result["create_url"] = self.get_create_url()
 396 | 
 397 |         if not self.object:
 398 |             return result
 399 | 
 400 |         talks, speakers = self.question_scope
 401 |         result.update(
 402 |             question_answer_summary(
 403 |                 question=self.object, talks=talks, speakers=speakers
 404 |             )
 405 |         )
 406 |         result["grouped_answers_json"] = json.dumps(
 407 |             list(result["grouped_answers"]), cls=I18nStrJSONEncoder
 408 |         )
 409 |         if self.action == "detail":
 410 |             result["base_search_url"] = self.base_search_url
 411 |             result["filterset"] = self.filterset
 412 |             result["filter_table_name"] = self.filter_table_name
 413 |         return result
