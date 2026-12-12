class Solution:
    def exclusiveTime(self, n: int, logs: list[str]) -> list[int]:
        stack = []
        res = [0]*n
        prev_time = 0
        for  log in logs:
            f_id,action,time = log.split(":")
            f_id,time = int(f_id),int(time)
            if action == "start":
                if stack:
                    res[stack[-1]]+=time-prev_time
                prev_time = time
                stack.append(f_id)
            else:
                res[stack.pop()]+=time-prev_time+1
                prev_time = time+1
        return res