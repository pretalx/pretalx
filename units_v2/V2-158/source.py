 514 |     def render(self, record, table, value, bound_column, **kwargs):
 515 |         answer = table.get_answer_for_question(record, self.question.id)
 516 | 
 517 |         if not answer:
 518 |             return self.placeholder
 519 | 
 520 |         # Ensure table.context exists so TemplateColumn.render() sees our answer
 521 |         # Must be a Django Context object, not a plain dict, for update() context manager
 522 |         if not hasattr(table, "context") or table.context is None:
 523 |             table.context = Context()
 524 |         table.context["answer"] = answer
 525 |         return super().render(record, table, value, bound_column, **kwargs)
