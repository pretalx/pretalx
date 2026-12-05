 699 |     @cached_property
 700 |     def picture_options(self):
 701 |         current = None
 702 |         if self.current_picture and self.current_picture.has_avatar:
 703 |             current = {
 704 |                 "pk": self.current_picture.pk,
 705 |                 "url": self.current_picture.avatar.url,
 706 |                 "thumbnail_url": self.current_picture.get_avatar_url(
 707 |                     thumbnail="default"
 708 |                 )
 709 |                 or self.current_picture.avatar.url,
 710 |             }
 711 | 
 712 |         other_pictures = []
 713 |         if self.user and not self.upload_only:
 714 |             with scopes_disabled():
 715 |                 pictures = (
 716 |                     ProfilePicture.objects.filter(user=self.user)
 717 |                     .filter(avatar__gt="")
 718 |                     .annotate(event_count=Count("speakers__event", distinct=True))
 719 |                     .select_related("user")
 720 |                     .prefetch_related("speakers__event")
 721 |                     .order_by("-updated")
 722 |                 )
 723 |                 for pic in pictures:
 724 |                     is_current = (
 725 |                         self.current_picture and pic.pk == self.current_picture.pk
 726 |                     )
 727 |                     event_count = pic.event_count
 728 |                     if event_count == 1:
 729 |                         first_speaker = next(iter(pic.speakers.all()), None)
 730 |                         label = str(first_speaker.event.name) if first_speaker else ""
 731 |                     elif event_count > 1:
 732 |                         label = _("{count} events").format(count=event_count)
 733 |                     else:
 734 |                         label = ""
 735 |                     other_pictures.append(
 736 |                         {
 737 |                             "pk": pic.pk,
 738 |                             "url": pic.avatar.url,
 739 |                             "thumbnail_url": pic.get_avatar_url(thumbnail="default")
 740 |                             or pic.avatar.url,
 741 |                             "label": label,
 742 |                             "is_current": is_current,
 743 |                         }
 744 |                     )
 745 |         return {"current_picture": current, "other_pictures": other_pictures}
