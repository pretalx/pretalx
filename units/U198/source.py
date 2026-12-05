 635 |     @cached_property
 636 |     def active_resources(self):
 637 |         resources = [
 638 |             resource
 639 |             for resource in self.resources.all()
 640 |             if resource.link or (resource.resource and resource.resource.name != "None")
 641 |         ]
 642 |         resources.sort(key=lambda resource: resource.link or "")
 643 |         return resources
