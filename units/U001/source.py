  31 |     def __init__(
  32 |         self,
  33 |         *args,
  34 |         event,
  35 |         name=None,
  36 |         with_email=True,
  37 |         essential_only=False,
  38 |         is_orga=False,
  39 |         **kwargs,
  40 |     ):
  41 |         self.event = event
  42 |         self.essential_only = essential_only
  43 |         self.is_orga = is_orga
  44 |         instance = kwargs.get("instance")
  45 |         self.user = instance.user if instance else None
  46 |         self._show_email = with_email and instance is not None and not essential_only
  47 |         self._show_locale = (
  48 |             is_orga
  49 |             and not essential_only
  50 |             and instance is not None
  51 |             and len(event.named_locales) > 1
  52 |         )
  53 | 
  54 |         super().__init__(*args, **kwargs)
  55 | 
  56 |         if self.event and "availabilities" in self.fields:
  57 |             self.fields["availabilities"].event = self.event
  58 |             self.fields["availabilities"].instance = self.instance
  59 |             self.fields["availabilities"].set_initial_from_instance()
  60 |             self.initial["availabilities"] = self.fields["availabilities"].initial
  61 | 
  62 |         if self.instance and self.instance.name:
  63 |             name_initial = self.instance.name
  64 |         else:
  65 |             name_initial = name or (self.user.name if self.user else None)
  66 |         name_field = User._meta.get_field("name")
  67 |         self.fields["name"] = name_field.formfield(
  68 |             initial=name_initial,
  69 |             disabled=self.read_only,
  70 |             help_text=name_field.help_text,
  71 |         )
  72 |         self._update_cfp_texts("name")
  73 | 
  74 |         if self._show_email:
  75 |             email_field = self.fields["email"]
  76 |             account_email = self.user.email if self.user else None
  77 |             if account_email:
  78 |                 email_field.widget.attrs.setdefault("placeholder", account_email)
  79 |                 if not email_field.help_text:
  80 |                     email_field.help_text = _(
  81 |                         "Leave empty to use the account email address ({email})."
  82 |                     ).format(email=account_email)
  83 |         else:
  84 |             self.fields.pop("email", None)
  85 | 
  86 |         if self._show_locale:
  87 |             locale_field = self.fields["locale"]
  88 |             locale_names = dict(self.event.named_locales)
  89 |             fallback = self.user.locale if self.user else None
  90 |             if fallback not in self.event.locales:
  91 |                 fallback = self.event.locale
  92 |             locale_field.choices = [
  93 |                 (
  94 |                     "",
  95 |                     _("Automatic ({locale})").format(
  96 |                         locale=locale_names.get(fallback, fallback)
  97 |                     ),
  98 |                 ),
  99 |                 *self.event.named_locales,
 100 |             ]
 101 |         else:
 102 |             self.fields.pop("locale", None)
 103 | 
 104 |         if "avatar" in self.fields:
 105 |             current_picture = (
 106 |                 self.instance.profile_picture
 107 |                 if self.instance and not self.instance._state.adding
 108 |                 else None
 109 |             )
 110 |             self.fields["avatar"].user = self.user
 111 |             self.fields["avatar"].current_picture = current_picture
 112 |             self.fields["avatar"].upload_only = self.is_orga
 113 |             self.fields["avatar"].set_widget_data()
 114 | 
 115 |         if self.field_configuration:
 116 |             field_order = [
 117 |                 field_data["key"] for field_data in self.field_configuration.values()
 118 |             ]
 119 |             self._reorder_fields(field_order)
 120 |         else:
 121 |             for field_name, field in self.fields.items():
 122 |                 if label := cfp_field_label(self.event, field_name):
 123 |                     field.label = label
 124 | 
 125 |         if (
 126 |             "biography" in self.fields
 127 |             and self.user
 128 |             and not self.is_orga
 129 |             and not self.read_only
 130 |             and not getattr(self.instance, "biography", None)
 131 |         ):
 132 |             suggestions = list(
 133 |                 other_speaker_profiles(self.instance)
 134 |                 .filter(biography__gt="")
 135 |                 .values_list("pk", "event__name", "biography")
 136 |             )
 137 |             if suggestions:
 138 |                 self.fields["biography"].widget = BiographyWidget(
 139 |                     suggestions=[
 140 |                         {"id": pk, "event_name": event_name, "biography": bio}
 141 |                         for pk, event_name, bio in suggestions
 142 |                     ]
 143 |                 )
 144 | 
 145 |         if not self.is_orga:
 146 |             self.fields.pop("internal_notes", None)
 147 | 
 148 |         if self.is_bound and not self.is_valid() and "availabilities" in self.errors:
 149 |             self.data = self.data.copy()
 150 |             self.data["availabilities"] = self.initial["availabilities"]
