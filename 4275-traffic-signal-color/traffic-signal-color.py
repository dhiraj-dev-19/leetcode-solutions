class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            result="Green"
        elif timer == 30:
            result="Orange"
        elif 30 < timer<=90:
            result="Red"
        else :
            result="Invalid"
        return result         
        