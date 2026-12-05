 435 |     def _apply_ordering(self, queryset, ordering):
 436 |         """Apply multi-column ordering to the queryset, handling function-based columns.
 437 | 
 438 |         django_tables2's default ordering mechanism (TableQuerysetData.order_by) has a
 439 |         limitation: when a column's order() method returns modified=True, it stops
 440 |         processing subsequent columns. This means multi-column sorting doesn't work
 441 |         when function-based columns are involved.
 442 | 
 443 |         This method applies all ordering ourselves by:
 444 |         1. Iterating through all columns in the ordering
 445 |         2. For function-based columns (FunctionOrderMixin), applying their annotation
 446 |         3. For columns with apply_custom_ordering (like QuestionColumn), using that
 447 |         4. For traditional columns, using their accessor
 448 |         5. Applying all orderings at once with a single order_by() call
 449 | 
 450 |         This ensures multi-column sorting works correctly even when mixing function-based
 451 |         and traditional columns.
 452 |         """
 453 |         if not ordering:
 454 |             return queryset
 455 | 
 456 |         order_by_fields = []
 457 |         for field in ordering:
 458 |             descending = field.startswith("-")
 459 |             column_name = field[1:] if descending else field
 460 |             if column_name not in self.columns:
 461 |                 continue
 462 | 
 463 |             bound_column = self.columns[column_name]
 464 |             column = bound_column.column
 465 | 
 466 |             # Check if this is a FunctionOrderMixin column
 467 |             if (
 468 |                 hasattr(column, "apply_function_ordering")
 469 |                 and column.order_function_lookup
 470 |             ):
 471 |                 queryset, order_keys = column.apply_function_ordering(
 472 |                     queryset, descending
 473 |                 )
 474 |                 order_by_fields.extend(order_keys)
 475 |             # Check if this column has apply_custom_ordering (e.g., QuestionColumn)
 476 |             elif hasattr(column, "apply_custom_ordering"):
 477 |                 queryset, order_keys = column.apply_custom_ordering(
 478 |                     queryset, descending
 479 |                 )
 480 |                 order_by_fields.extend(order_keys)
 481 |             elif bound_column.order_by:
 482 |                 for accessor in bound_column.order_by:
 483 |                     accessor_str = str(accessor)
 484 |                     if descending and not accessor_str.startswith("-"):
 485 |                         order_by_fields.append(f"-{accessor_str}")
 486 |                     elif not descending and accessor_str.startswith("-"):
 487 |                         order_by_fields.append(accessor_str[1:])
 488 |                     else:
 489 |                         order_by_fields.append(accessor_str)
 490 |             elif self._is_model_field(column_name):
 491 |                 order_key = f"-{column_name}" if descending else column_name
 492 |                 order_by_fields.append(order_key)
 493 |             # Skip columns that can't be ordered (e.g., deleted question columns)
 494 | 
 495 |         if order_by_fields:
 496 |             # Add pk tiebreaker field here so it only goes to the db, not to
 497 |             # the template-defining _order_by
 498 |             order_by_fields.append("pk")
 499 |             queryset = queryset.order_by(*order_by_fields)
 500 | 
 501 |         return queryset
