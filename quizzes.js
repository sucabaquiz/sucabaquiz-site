// One entry per quiz. Key = short URL (sucabaquiz.com/<key>).
// questions = number of scored questions, pass = score needed to pass.
// video = link to this quiz on YouTube, next = link to the next quiz (both optional).
window.SQ_QUIZZES = {
  // Permanent card for every regular 25-question quiz (one QR code for all). Never rename or delete.
  // expires = hours after which an old, unfinished or finished game starts fresh (this page is reused for many videos).
  score: {
    title: "25-Question Score Card",
    subtitle: "Works with every regular SucabaQuiz video",
    questions: 25,
    expires: 6,
    theme: { main: "#4A1D8F", accent: "#FC0432", soft: "#F5F0FF" },
    rounds: [[1, "Easy"], [9, "Medium"], [18, "Hard"], [25, "Final"]],
    next: "https://www.youtube.com/@SucabaQuiz/videos"
  },
  ny001: {
    title: "New Year Quiz 001",
    subtitle: "New Year's Eve around the world",
    questions: 25,
    theme: { main: "#18244E", accent: "#BE8C28", soft: "#F2ECDC" },
    rounds: [[1, "Easy"], [9, "Medium"], [18, "Hard"], [25, "Final"]],
    next: "https://www.youtube.com/@SucabaQuiz/videos"
  },
  uk001: {
    title: "UK Quiz 001",
    subtitle: "How well do you know Britain?",
    questions: 25,
    pass: 20,
    theme: { main: "#5A3418", accent: "#C8611A", soft: "#F3E6CC" },
    rounds: [[1, "Easy"], [9, "Medium"], [18, "Hard"], [25, "Final"]],
    next: "https://www.youtube.com/@SucabaQuiz/videos"
  }
};
window.SQ_CHANNEL = "https://www.youtube.com/@SucabaQuiz?sub_confirmation=1";
