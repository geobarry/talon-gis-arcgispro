from talon import Module, actions, axquery

mod=Module()

mod.list("arc_label_expression_control","automation_id for control in label class label expression panel")

@mod.action_class
class Actions:
    def arc_label_class_fields():
        """Places focus on the fields list box in the label class panel"""
        # unable to get to it via automation alone so start with Label Expression sub tab
        actions.user.arc_label_group('.*LabelClass.*','Label Expression')
        # then use tab key
        actions.user.key_to_matching_element("tab",[("name","Field List")])
        
    def arc_label_expression_control(prop_str: str):
        """places focus on and possibly toggles designated control within label expression panel"""
        query_str=actions.user.get_query_string(prop_str)
        control=axquery.query(query_str)
        print(f'control: {control}')
        actions.user.act_on_element(control,'select')