// 핵심 퀴즈: 답을 고르면 채점하고 해설을 엽니다. 답안은 저장하거나 전송하지 않습니다.
document.querySelectorAll(".gq").forEach((quiz) => {
  const total = Number(quiz.dataset.total);
  let done = 0;
  let right = 0;
  const now = quiz.querySelector(".gq-now");
  const message = quiz.querySelector(".gq-msg");

  const update = () => {
    now.textContent = done;
    if (done < total) { message.textContent = ""; return; }
    const tone = right === total ? "모두 맞혔습니다. 다음 차시로 가 볼까요?"
      : right >= total * 0.6 ? "잘했습니다. 틀린 문제의 해설을 한 번 더 읽어 보세요."
      : "핵심 개념을 다시 읽고 한 번 더 풀어 보세요.";
    message.textContent = `맞힌 문제 ${right}개. ${tone}`;
  };

  quiz.querySelectorAll(".gq-item").forEach((item) => {
    const buttons = [...item.querySelectorAll(".gq-choice")];
    buttons.forEach((button) => button.addEventListener("click", () => {
      if (item.classList.contains("is-done")) return;
      const ok = button.dataset.ok === "1";
      item.classList.add("is-done");
      buttons.forEach((b) => {
        b.setAttribute("aria-disabled", "true");
        if (b.dataset.ok === "1") b.classList.add("is-right");
      });
      if (!ok) button.classList.add("is-wrong");
      item.querySelector(".gq-why").hidden = false;
      const result = item.querySelector(".gq-result");
      result.textContent = ok ? "맞았습니다" : "아쉽습니다";
      result.classList.toggle("is-ok", ok);
      done += 1;
      right += ok ? 1 : 0;
      update();
    }));
  });

  quiz.querySelector(".gq-reset").addEventListener("click", () => {
    done = 0;
    right = 0;
    quiz.querySelectorAll(".gq-item").forEach((item) => {
      item.classList.remove("is-done");
      item.querySelector(".gq-why").hidden = true;
      item.querySelectorAll(".gq-choice").forEach((b) => {
        b.classList.remove("is-right", "is-wrong");
        b.removeAttribute("aria-disabled");
      });
    });
    update();
    quiz.scrollIntoView();
  });
});
