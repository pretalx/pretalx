 149 | def adopt_profile_picture(profile, user):
 150 |     picture = profile.profile_picture
 151 |     if not picture:
 152 |         return
 153 |     if picture.user_id is None:
 154 |         picture.user = user
 155 |         picture.save(update_fields=["user"])
 156 |     if not user.profile_picture_id:
 157 |         user.profile_picture = picture
 158 |         user.save(update_fields=["profile_picture"])
