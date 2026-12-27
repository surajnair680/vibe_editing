"""V4 cover: its opening frame, message and caption 65 px higher (cover only), so the profile grid does not cut the message"""
import sys, cv2; sys.path.insert(0, "versions/work"); import v4
M = v4.M; n = 40; c = cv2.VideoCapture("work/final/base.mp4"); c.set(1, n); f = cv2.cvtColor(c.read()[1], cv2.COLOR_BGR2RGB)
msg = M.msg; M.msg = lambda o, x, y, w=960: msg(o, x, y - 65, w); x, y, *r = M.SPOT["open"]; M.SPOT["open"] = (x, y - 65, *r)
cv2.imwrite("versions/covers/79_V4_cover.jpg", cv2.cvtColor(M.compose(f, n, 1.38), cv2.COLOR_RGB2BGR), [1, 96])
