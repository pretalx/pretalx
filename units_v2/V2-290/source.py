  98 | def remove_team_member(*, team, member, actor):
  99 |     team.members.remove(member)
 100 |     team.log_action(
 101 |         "pretalx.team.remove_member",
 102 |         person=actor,
 103 |         orga=True,
 104 |         data={
 105 |             "code": member.code,
 106 |             "name": member.get_display_name(),
 107 |             "email": member.email,
 108 |         },
 109 |     )
 110 |     with scopes_disabled():
 111 |         for token in member.api_tokens.active().filter(
 112 |             Q(all_events=True) | Q(limit_events__in=team.events)
 113 |         ):
 114 |             update_token_events(token)
