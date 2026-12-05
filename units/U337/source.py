 132 |     @property
 133 |     def template_name(self):
 134 |         control = "range" if self.control == RANGE else "widget"
 135 |         return f"common/tables/controls/{control}.html"
