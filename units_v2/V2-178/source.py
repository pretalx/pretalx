 299 |     def get_plugin_tiles(self):
 300 |         tiles = []
 301 |         for __, response in dashboard_tile.send_robust(sender=self.request.event):
 302 |             if isinstance(response, list):
 303 |                 tiles.extend(response)
 304 |             else:
 305 |                 tiles.append(response)
 306 |         return tiles
