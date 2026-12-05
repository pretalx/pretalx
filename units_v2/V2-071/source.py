 396 |     def create(self, validated_data):
 397 |         image = validated_data.pop("image", None)
 398 |         tags = validated_data.pop("tags", None) or ()
 399 |         assigned_reviewers = validated_data.pop("assigned_reviewers", None)
 400 |         if "get_duration" in validated_data:
 401 |             validated_data["duration"] = validated_data.pop("get_duration")
 402 |         if not validated_data.get("content_locale"):
 403 |             validated_data["content_locale"] = self.event.locale
 404 | 
 405 |         submission = create_submission(
 406 |             submission=Submission(**validated_data),
 407 |             user=self.context["request"].user,
 408 |             orga=True,
 409 |             tags=tags,
 410 |         )
 411 |         if assigned_reviewers is not None:
 412 |             submission.assigned_reviewers.set(assigned_reviewers)
 413 |         if image:
 414 |             self._store_image(submission, image)
 415 |         return submission
