// const topicEl = document.getElementById("topic");
// const levelEl = document.getElementById("level");
// const feedbackEl = document.getElementById("feedback");
// const lectureText = document.getElementById("lectureText");
// const examplesList = document.getElementById("examplesList");

// const generateBtn = document.getElementById("generateBtn");
// const askAgainBtn = document.getElementById("askAgainBtn");
// const nextQuizBtn = document.getElementById("nextQuizBtn");
// const lectureSection = document.getElementById("lectureSection");
// const feedbackSection = document.getElementById("feedbackSection");
// const loaderDiv = document.getElementById("loader");

// // Helper: display lecture and examples
// function displayResults(data) {
//     lectureText.textContent = data.lecture || "No lecture generated.";
//     examplesList.innerHTML = `<li>${(data.examples || "").replace(/\n/g, "</li><li>")}</li>`;
//     lectureSection.style.display = "block";
//     feedbackSection.style.display = "block";
// }

// // Generate Lecture
// async function generateLecture() {
//     try {
//         loaderDiv.style.display = "block";
//         lectureSection.style.display = "none";
//         feedbackSection.style.display = "none";

//         const res = await fetch("/generate", {
//             method: "POST",
//             headers: { "Content-Type": "application/json" },
//             body: JSON.stringify({
//                 topic: topicEl.value,
//                 level: levelEl.value,
//                 feedback: ""
//             })
//         });

//         const data = await res.json();
//         loaderDiv.style.display = "none";
//         displayResults(data);
//     } catch (err) {
//         loaderDiv.style.display = "none";
//         alert("Error generating lecture: " + err.message);
//     }
// }

// // Ask Again (for feedback)
// async function askAgain() {
//     const feedback = feedbackEl.value.trim();
//     if (!feedback) return alert("Please enter feedback first.");

//     try {
//         loaderDiv.style.display = "block";
//         const res = await fetch("/ask_again", {
//             method: "POST",
//             headers: { "Content-Type": "application/x-www-form-urlencoded" },
//             body: new URLSearchParams({ feedback })
//         });
//         const data = await res.json();
//         loaderDiv.style.display = "none";
//         displayResults(data);
//         feedbackEl.value = "";
//     } catch (err) {
//         loaderDiv.style.display = "none";
//         alert("Error: " + err.message);
//     }
// }

// // Generate Quiz
// async function nextQuiz() {
//     try {
//         loaderDiv.style.display = "block";
//         lectureSection.style.display = "none";
//         feedbackSection.style.display = "none";

//         const res = await fetch("/end_loop", { method: "POST" });
        
// const data = await res.json(); // assuming API returns array of questions in the required format
// console.log(data);


//     } catch (err) {
//         loaderDiv.style.display = "none";
//         alert("Error generating quiz: " + err.message);
//     }
// }

// generateBtn.addEventListener("click", generateLecture);
// askAgainBtn.addEventListener("click", askAgain);
// nextQuizBtn.addEventListener("click", nextQuiz);
























// ---------------------------
// ELEMENTS
// ---------------------------
const topicEl = document.getElementById("topic");
const levelEl = document.getElementById("level");
const feedbackEl = document.getElementById("feedback");
const lectureText = document.getElementById("lectureText");
const examplesList = document.getElementById("examplesList");

const generateBtn = document.getElementById("generateBtn");
const askAgainBtn = document.getElementById("askAgainBtn");
const nextQuizBtn = document.getElementById("nextQuizBtn");
const lectureSection = document.getElementById("lectureSection");
const feedbackSection = document.getElementById("feedbackSection");
const loaderDiv = document.getElementById("loader");

// Quiz elements
const quizDiv = document.getElementById("quiz");
const questionElement = document.getElementById("question");
const answerButtons = document.getElementById("answer-buttons");
const nextButton = document.getElementById("next-btn");

// ---------------------------
// STATE
// ---------------------------
let currentQuestionIndex = 0;
let score = 0;
let questions = [];

// ---------------------------
// LECTURE FUNCTIONS
// ---------------------------
function displayResults(data) {
    lectureText.textContent = data.lecture || "No lecture generated.";
    examplesList.innerHTML = `<li>${(data.examples || "").replace(/\n/g, "</li><li>")}</li>`;
    lectureSection.style.display = "block";
    feedbackSection.style.display = "block";
    quizDiv.style.display = "none";
}

async function generateLecture() {
    try {
        loaderDiv.style.display = "block";
        lectureSection.style.display = "none";
        feedbackSection.style.display = "none";
        quizDiv.style.display = "none";

        const res = await fetch("/generate", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                topic: topicEl.value,
                level: levelEl.value,
                feedback: ""
            })
        });

        const data = await res.json();
        loaderDiv.style.display = "none";
        displayResults(data);
    } catch (err) {
        loaderDiv.style.display = "none";
        alert("Error generating lecture: " + err.message);
    }
}

// ---------------------------
// FEEDBACK / ASK AGAIN
// ---------------------------
async function askAgain() {
    const feedback = feedbackEl.value.trim();
    if (!feedback) return alert("Please enter feedback first.");

    try {
        loaderDiv.style.display = "block";
        const res = await fetch("/ask_again", {
            method: "POST",
            headers: { "Content-Type": "application/x-www-form-urlencoded" },
            body: new URLSearchParams({ feedback })
        });
        const data = await res.json();
        loaderDiv.style.display = "none";
        displayResults(data);
        feedbackEl.value = "";
    } catch (err) {
        loaderDiv.style.display = "none";
        alert("Error: " + err.message);
    }
}



// ---------------------------
// QUIZ FUNCTIONS
// ---------------------------
// ---------------------------
// QUIZ FUNCTIONS
// ---------------------------
async function nextQuiz() {
    try {
        loaderDiv.style.display = "block";
        lectureSection.style.display = "none";
        feedbackSection.style.display = "none";

        const res = await fetch("/end_loop", { method: "POST" });
        let data = await res.json();

        console.log("Raw API response:", data);

        // Make sure quiz is an array
        let questionsData = data.quiz;

        // If it's a string, parse it
        if (typeof questionsData === "string") {
            try {
                questionsData = JSON.parse(questionsData);
            } catch (err) {
                console.error("Failed to parse quiz string:", err);
                loaderDiv.style.display = "none";
                alert("Quiz data is invalid.");
                return;
            }
        }

        // Validate that it's an array
        if (!Array.isArray(questionsData) || questionsData.length === 0) {
            loaderDiv.style.display = "none";
            alert("No quiz questions available.");
            return;
        }

        questions = questionsData;
        currentQuestionIndex = 0;
        score = 0;

        loaderDiv.style.display = "none";
        showQuiz();
    } catch (err) {
        loaderDiv.style.display = "none";
        alert("Error generating quiz: " + err.message);
    }
}

function showQuiz() {
    quizDiv.style.display = "block";
    resetState();
    showQuestion();
}

function showQuestion() {
    resetState();
    const currentQuestion = questions[currentQuestionIndex];

    if (!currentQuestion || !currentQuestion.answers) {
        alert("Question format is invalid.");
        return;
    }

    questionElement.textContent = `${currentQuestionIndex + 1}: ${currentQuestion.question}`;

    currentQuestion.answers.forEach(answer => {
        const button = document.createElement("button");
        button.textContent = answer.text;
        button.classList.add("btn");
        answerButtons.appendChild(button);
        if (answer.correct) button.dataset.correct = answer.correct;
        button.addEventListener("click", selectAnswer);
    });
}

function resetState() {
    nextButton.style.display = "none";
    while (answerButtons.firstChild) {
        answerButtons.removeChild(answerButtons.firstChild);
    }
}

function selectAnswer(e) {
    const selectedBtn = e.target;
    const isCorrect = selectedBtn.dataset.correct === "true";
    if (isCorrect) score++;

    Array.from(answerButtons.children).forEach(button => {
        if (button.dataset.correct === "true") button.classList.add("correct");
        else button.classList.add("incorrect");
        button.disabled = true;
    });

    nextButton.style.display = "block";
}

function showScore() {
    resetState();
    questionElement.textContent = `You scored ${score} out of ${questions.length}!`;
    nextButton.textContent = "Play Again";
    nextButton.style.display = "block";
}

function handleNextButton() {
    currentQuestionIndex++;
    if (currentQuestionIndex < questions.length) showQuestion();
    else showScore();
}

// ---------------------------
// EVENT LISTENERS
// ---------------------------
generateBtn.addEventListener("click", generateLecture);
askAgainBtn.addEventListener("click", askAgain);
nextQuizBtn.addEventListener("click", nextQuiz);
nextButton.addEventListener("click", () => {
    if (currentQuestionIndex < questions.length) handleNextButton();
    else showQuiz(); // restart quiz
});
