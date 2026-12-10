from talon import Module, actions

mod=Module()

@mod.action_class
class Actions:
    def dummy():
        """doesn't do anything"""
        pass