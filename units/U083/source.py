 685 | def available_submission_types_for_submitter(event, *, access_code=None, instance=None):
 686 |     """Submission types a submitter may pick when creating or editing.
 687 | 
 688 |     Locks to the instance's current type once the proposal has moved past
 689 |     SUBMITTED or the CfP is closed; otherwise filters by access code, by
 690 |     per-type and global deadlines, and always includes the instance's
 691 |     current type so an existing selection survives a deadline.
 692 | 
 693 |     Returns the types and whether the access code determined them.
 694 |     """
 695 |     submission_types = event.submission_types
 696 |     if (
 697 |         instance
 698 |         and not instance._state.adding
 699 |         and (instance.state != SubmissionStates.SUBMITTED or not event.cfp.is_open)
 700 |     ):
 701 |         return submission_types.filter(pk=instance.submission_type_id), False
 702 | 
 703 |     restricted_by_access_code = False
 704 |     if access_code and access_code.submission_types.exists():
 705 |         restricted_by_access_code = True
 706 |         pks = set(access_code.submission_types.values_list("pk", flat=True))
 707 |     elif access_code:
 708 |         pks = set(
 709 |             submission_types.filter(requires_access_code=False).values_list(
 710 |                 "pk", flat=True
 711 |             )
 712 |         )
 713 |     else:
 714 |         queryset = submission_types.filter(requires_access_code=False)
 715 |         _now = now()
 716 |         if not event.cfp.deadline or event.cfp.deadline >= _now:
 717 |             queryset = queryset.exclude(deadline__lt=_now)
 718 |         else:
 719 |             queryset = queryset.filter(deadline__gte=_now)
 720 |         pks = set(queryset.values_list("pk", flat=True))
 721 | 
 722 |     if instance and not instance._state.adding:
 723 |         pks |= {instance.submission_type_id}
 724 |     return submission_types.filter(pk__in=pks), restricted_by_access_code
