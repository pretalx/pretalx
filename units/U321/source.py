 100 |     @extend_schema(
 101 |         summary="Invite Member to Team",
 102 |         tags=["teams"],
 103 |         description="Creates a team invite, and sends an invite.",
 104 |         request=TeamInviteCreateSerializer,
 105 |     )
 106 |     @action(detail=True, methods=["post"])
 107 |     def invite(self, request, *args, **kwargs):
 108 |         team = self.get_object()
 109 |         input_serializer = TeamInviteCreateSerializer(data=request.data)
 110 |         input_serializer.is_valid(raise_exception=True)
 111 |         email = input_serializer.validated_data["email"]
 112 | 
 113 |         try:
 114 |             invite = create_team_invite(team=team, email=email)
 115 |         except DjangoValidationError as exc:
 116 |             raise exceptions.ValidationError(exc.messages[0]) from None
 117 | 
 118 |         output_serializer = TeamInviteSerializer(
 119 |             invite, context=self.get_serializer_context()
 120 |         )
 121 |         return Response(output_serializer.data, status=status.HTTP_201_CREATED)
