import cv2
from datetime import datetime
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from ultralytics import solutions


# 메일 문구를 꾸미기 위해 send_email 함수만 바꾼 알람
class MyAlarm(solutions.SecurityAlarm):
    def send_email(self, im0, records=2):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        message = MIMEMultipart("related")
        message["From"] = self.from_email
        message["To"] = self.to_email
        message["Subject"] = f"🚨 [CCTV 알림] 자동차 {records}대 감지"

        html = f"""
        <div style="max-width:600px; font-family:'Malgun Gothic',sans-serif;
                    border:1px solid #ddd; border-radius:12px; overflow:hidden;">
          <div style="background:#d93025; color:#fff; padding:20px; font-size:22px; font-weight:bold;">
            🚨 차량 감지 알림
          </div>
          <div style="padding:20px; color:#333;">
            <p>CCTV에서 기준 대수 이상의 자동차가 감지되었습니다.</p>
            <table style="width:100%; border-collapse:collapse;">
              <tr><td style="padding:8px; background:#f5f5f5;">감지 시각</td><td style="padding:8px;">{now}</td></tr>
              <tr><td style="padding:8px; background:#f5f5f5;">감지 대수</td><td style="padding:8px;"><b>{records}대</b></td></tr>
              <tr><td style="padding:8px; background:#f5f5f5;">장소</td><td style="padding:8px;">울산 CCTV</td></tr>
            </table>
            <img src="cid:capture" style="width:100%; margin-top:16px; border-radius:8px;">
            <p style="color:#999; font-size:12px;">이 메일은 YOLO 알람 프로그램이 자동으로 보냈습니다.</p>
          </div>
        </div>
        """
        message.attach(MIMEText(html, "html", "utf-8"))

        # 캡처 이미지를 본문 안에 넣기 (위의 cid:capture 와 연결)
        image = MIMEImage(cv2.imencode(".jpg", im0)[1].tobytes(), name="capture.jpg")
        image.add_header("Content-ID", "<capture>")
        message.attach(image)

        try:
            self.server.send_message(message)
            print("메일 보냈습니다")
        except Exception as e:
            print(f"메일 전송 실패: {e}")


#1 알람 도구 준비
alarm = MyAlarm(
    model="yolo11n.pt",
    records=2,      # 2개 이상 탐지되면 알람 메일 발송
    classes=[2],    # 2: car
    show=False,
    verbose=False,
)

#2 메일 설정: 비밀번호는 같은 폴더의 mail_config.py 에 작성 (GitHub에는 올라가지 않음)
#   from_email = "보내는 Gmail" / password = "앱 비밀번호" / to_email = "받는 메일"
try:
    from mail_config import from_email, password, to_email
except ImportError:
    from_email = password = to_email = ""

if from_email and password and to_email:
    alarm.authenticate(from_email, password, to_email)
else:
    print("메일 설정이 없어서 화면 표시만 합니다")

#3 CCTV 연결
url = "https://webcctv.its.ulsan.kr:7083/server1/live/A0049_01/SELF/playlist.m3u8"
cap = cv2.VideoCapture(url)

cv2.namedWindow("Alarm", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Alarm", 1280, 720)

#4 프레임을 하나씩 읽어서 검사
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = alarm(frame)
    cv2.imshow("Alarm", results.plot_im)

    if cv2.waitKey(1) & 0xFF == ord("q"):  # q를 누르면 종료
        break

#5 정리
cap.release()
cv2.destroyAllWindows()
print("끝")
