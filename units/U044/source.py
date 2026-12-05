 747 |     def get_context(self, name, value, attrs):
 748 |         context = super().get_context(name, value, attrs)
 749 |         widget_id = attrs.get("id", name) if attrs else name
 750 |         action = value.get("action") if isinstance(value, dict) else None
 751 |         if action in (None, "", "keep", "upload"):
 752 |             action = "upload" if self.stored_filename else "keep"
 753 |         picture_options = dict(self.picture_options)
 754 |         if action == "remove":
 755 |             picture_options["current_picture"] = None
 756 |         elif action.startswith("select_"):
 757 |             selected = next(
 758 |                 (
 759 |                     picture
 760 |                     for picture in picture_options["other_pictures"]
 761 |                     if str(picture["pk"]) == action[len("select_") :]
 762 |                 ),
 763 |                 None,
 764 |             )
 765 |             if selected:
 766 |                 picture_options["current_picture"] = {
 767 |                     key: selected[key] for key in ("pk", "url", "thumbnail_url")
 768 |                 }
 769 |                 picture_options["other_pictures"] = [
 770 |                     {**picture, "is_current": picture["pk"] == selected["pk"]}
 771 |                     for picture in picture_options["other_pictures"]
 772 |                 ]
 773 |         stored_filename = self.stored_filename if action == "upload" else None
 774 |         context["widget"].update(
 775 |             {
 776 |                 "widget_id": widget_id,
 777 |                 "stored_filename": stored_filename,
 778 |                 "action": action,
 779 |                 "can_remove": bool(
 780 |                     not self.is_required
 781 |                     and (picture_options["current_picture"] or stored_filename)
 782 |                 ),
 783 |                 **picture_options,
 784 |             }
 785 |         )
 786 |         return context
