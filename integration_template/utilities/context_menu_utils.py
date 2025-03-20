import win32com.client as comclt


class ContextMenuUtils:
    @staticmethod
    def click_in_context_menu():
        wsh = comclt.Dispatch("WScript.Shell")
        wsh.SendKeys("{ENTER}")
        wsh.SendKeys("{ENTER}")
