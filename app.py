from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        name = request.form.get("name")
        birth = request.form.get("birth")
        time = request.form.get("time")
        gender = request.form.get("gender")

        # 간단한 사주 해석 로직 (샘플)
        result = f"""<h2>{name}님의 사주 해석</h2>
        <p>출생: {birth} {time}, 성별: {gender}</p>
        <p><b>단기 운세</b>: 새로운 기회가 열리나, 준비가 필요합니다.</p>
        <p><b>중기 운세</b>: 경제적으로 안정되고 인간관계도 원활해질 수 있습니다.</p>
        <p><b>장기 운세</b>: 건강 관리가 핵심이며 꾸준한 자기계발이 필요합니다.</p>
        """
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
