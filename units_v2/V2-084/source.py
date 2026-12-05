 894 |     def get_step_context(self, step_id):
 895 |         step = self.flow.steps_dict.get(step_id)
 896 |         if not step:
 897 |             return {"error": "Step not found", "step_id": step_id}
 898 | 
 899 |         step_config = self.flow.get_step_config(step_id)
 900 |         ctx = {
 901 |             "step_id": step_id,
 902 |             "step": step,
 903 |             "step_title": step_config.get("title", getattr(step, "_title", step.label)),
 904 |             "step_text": step_config.get("text", getattr(step, "_text", "")),
 905 |         }
 906 | 
 907 |         match step_id:
 908 |             case CfPFlow.STEP_USER:
 909 |                 ctx["is_static"] = True
 910 |                 ctx["fields"] = []
 911 |                 ctx["available_fields"] = []
 912 |             case CfPFlow.STEP_QUESTIONS:
 913 |                 ctx["is_questions"] = True
 914 |                 ctx["fields"] = []
 915 |                 ctx["available_fields"] = []
 916 |                 for target, prefix in [
 917 |                     (QuestionTarget.SUBMISSION, "submission"),
 918 |                     (QuestionTarget.SPEAKER, "speaker"),
 919 |                 ]:
 920 |                     ctx[f"{prefix}_questions"] = self._get_questions_by_target(
 921 |                         target, active=True
 922 |                     )
 923 |                     ctx[f"inactive_{prefix}_questions"] = self._get_questions_by_target(
 924 |                         target, active=False
 925 |                     )
 926 |             case _:
 927 |                 ctx["is_static"] = False
 928 |                 ctx["fields"] = self._get_step_fields(step, step_config)
 929 |                 ctx["available_fields"] = self._get_available_fields(step)
 930 |         return ctx
