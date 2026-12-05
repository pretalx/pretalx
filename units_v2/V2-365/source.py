 421 |     def save(self):
 422 |         data = self.cleaned_data
 423 |         if user_id := data.get("user_id"):
 424 |             return user_id
 425 | 
 426 |         user = create_user(
 427 |             email=data["register_email"],
 428 |             name=data["register_name"],
 429 |             password=data["register_password"],
 430 |         )
 431 |         data["user_id"] = user.pk
 432 |         return user.pk
