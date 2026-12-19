// One entry per quiz. Key = short URL (sucabaquiz.com/<key>).
// questions = number of scored questions, pass = score needed to pass.
// video = link to this quiz on YouTube, next = link to the next quiz (both optional).
window.SQ_QUIZZES = {
  uk001: {
    title: "UK Quiz 001",
    subtitle: "Can You Pass a British Knowledge Test?",
    questions: 25,
    pass: 20,
    theme: { main: "#5A3418", accent: "#C8611A", soft: "#F3E6CC" },
    rounds: [[1, "Easy"], [9, "Medium"], [18, "Hard"], [25, "Final"]],
    next: "https://www.youtube.com/@SucabaQuiz/videos"
  }
};
window.SQ_CHANNEL = "https://www.youtube.com/@SucabaQuiz?sub_confirmation=1";
