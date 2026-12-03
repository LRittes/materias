import { useState, useEffect, useRef } from "react";
import scenarios from "./scenarios";
import "./App.css";

const GOOGLE_SCRIPT_URL = "https://script.google.com/macros/s/AKfycbxcX339suzzT7P58TXUq37DpWlLvOgtFUFGBDfuaVyA-L-RK3H_oFq-Hhpg3ud7cSyi8Q/exec";

const TOTAL = 10;

function pickScenarios(all, n) {
  const ubiquos = all.filter((s) => s.answer === true);
  const nao = all.filter((s) => s.answer === false);
  const pickN = (arr, k) => [...arr].sort(() => Math.random() - 0.5).slice(0, k);
  const half = Math.floor(n / 2);
  return [...pickN(ubiquos, n - half), ...pickN(nao, half)].sort(() => Math.random() - 0.5);
}

const SCREEN = { NAME: "name", QUIZ: "quiz", RESULT: "result" };

export default function App() {
  const [screen, setScreen] = useState(SCREEN.NAME);
  const [name, setName] = useState("");
  const [nameErr, setNameErr] = useState(false);
  const [picked, setPicked] = useState([]);
  const [index, setIndex] = useState(0);
  const [answers, setAnswers] = useState([]);
  const [choice, setChoice] = useState(null);
  const [leaving, setLeaving] = useState(false);
  const inputRef = useRef(null);

  useEffect(() => {
    if (screen === SCREEN.NAME) setTimeout(() => inputRef.current?.focus(), 100);
  }, [screen]);

  function handleStart(e) {
    e.preventDefault();
    if (!name.trim()) { setNameErr(true); return; }
    setNameErr(false);
    setPicked(pickScenarios(scenarios, TOTAL));
    setIndex(0);
    setAnswers([]);
    setChoice(null);
    setScreen(SCREEN.QUIZ);
  }

  function handleAnswer(val) {
    if (choice !== null) return;
    setChoice(val);
    setTimeout(() => {
      const next = [...answers, { scenario: picked[index], chosen: val }];
      setAnswers(next);
      if (index + 1 < TOTAL) {
        setLeaving(true);
        setTimeout(() => {
          setIndex((i) => i + 1);
          setChoice(null);
          setLeaving(false);
        }, 400);
      } else {
        submitResult(next);
        setScreen(SCREEN.RESULT);
      }
    }, 1000);
  }

  async function submitResult(ans) {
    const score = ans.filter((a) => a.chosen === a.scenario.answer).length;
    try {
      const form = new FormData();
      form.append("name", name.trim());
      form.append("score", score);
      form.append("total", TOTAL);
      form.append("ts", new Date().toISOString());
      await fetch(GOOGLE_SCRIPT_URL, {
        method: "POST",
        mode: "no-cors",
        body: form,
      });
    } catch (_) { }
  }

  return (
    <div className="app">
      <div className="noise" aria-hidden />
      {screen === SCREEN.NAME && <NameScreen name={name} setName={setName} onStart={handleStart} err={nameErr} inputRef={inputRef} />}
      {screen === SCREEN.QUIZ && <QuizScreen scenario={picked[index]} index={index} total={TOTAL} choice={choice} onAnswer={handleAnswer} leaving={leaving} />}
      {screen === SCREEN.RESULT && <ResultScreen answers={answers} name={name} onRetry={() => { setName(""); setScreen(SCREEN.NAME); }} />}
    </div>
  );
}

// ── Name Screen ────────────────────────────────────────────────────────────
function NameScreen({ name, setName, onStart, err, inputRef }) {
  return (
    <div className="screen name-screen">
      <div className="grid-bg" aria-hidden />
      <div className="name-card">
        <div className="chip">UBICOMP · 2025</div>
        <h1>
          Ubíquo<br />
          <span className="h1-accent">ou Não?</span>
        </h1>
        <p className="subtitle">
          10 cenários do cotidiano.<br />
          Você consegue identificar o que é computação ubíqua?
        </p>
        <form onSubmit={onStart}>
          <div className={`field ${err ? "field-err" : ""}`}>
            <input
              ref={inputRef}
              type="text"
              placeholder="Seu nome"
              value={name}
              onChange={(e) => { setName(e.target.value); }}
              maxLength={40}
              autoComplete="off"
              spellCheck={false}
            />
          </div>
          {err && <p className="err-msg">Digite seu nome para continuar</p>}
          <button type="submit" className="btn-primary">
            Começar
            <svg viewBox="0 0 24 24" fill="none" width="20" height="20">
              <path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" />
            </svg>
          </button>
        </form>
      </div>
      <div className="floating-tags" aria-hidden>
        {["IoT", "Context-Aware", "Ubicomp", "Sensores", "Edge AI", "Pervasivo", "Invisível", "Smart City"].map((t, i) => (
          <span key={i} className="tag" style={{ "--i": i }}>{t}</span>
        ))}
      </div>
    </div>
  );
}

// ── Quiz Screen ────────────────────────────────────────────────────────────
function QuizScreen({ scenario, index, total, choice, onAnswer, leaving }) {
  if (!scenario) return null;
  const answered = choice !== null;
  const correct = answered && choice === scenario.answer;

  return (
    <div className={`screen quiz-screen ${leaving ? "quiz-leave" : "quiz-enter"}`}>
      <header className="quiz-header">
        <span className="q-label">Questão</span>
        <div className="progress-track">
          <div className="progress-fill" style={{ width: `${(index / total) * 100}%` }} />
        </div>
        <span className="q-num">{index + 1}<em>/{total}</em></span>
      </header>

      <div className={`card ${answered ? (correct ? "card-correct" : "card-wrong") : ""}`}>
        <div className="card-emoji">{scenario.emoji}</div>
        <p className="card-text">{scenario.text}</p>
        <span className="card-cat">{scenario.category}</span>
      </div>

      <div className="btn-row">
        <button
          className={`btn-choice yes ${answered ? (scenario.answer === true ? "revealed-correct" : choice === true ? "revealed-wrong" : "dim") : ""}`}
          onClick={() => onAnswer(true)}
          disabled={answered}
        >
          <span className="choice-icon">✓</span>
          <span className="choice-label">Ubíquo</span>
        </button>
        <button
          className={`btn-choice no ${answered ? (scenario.answer === false ? "revealed-correct" : choice === false ? "revealed-wrong" : "dim") : ""}`}
          onClick={() => onAnswer(false)}
          disabled={answered}
        >
          <span className="choice-icon">✕</span>
          <span className="choice-label">Não Ubíquo</span>
        </button>
      </div>

      {answered && (
        <div className={`feedback-bar ${correct ? "fb-ok" : "fb-err"}`}>
          <strong>{correct ? "Correto! " : "Errado! "}</strong>
          {scenario.justification}
        </div>
      )}
    </div>
  );
}

// ── Result Screen ──────────────────────────────────────────────────────────
function ResultScreen({ answers, name, onRetry }) {
  const score = answers.filter((a) => a.chosen === a.scenario.answer).length;
  const pct = Math.round((score / answers.length) * 100);

  const medal = pct === 100 ? "🏆" : pct >= 80 ? "🥇" : pct >= 60 ? "🥈" : pct >= 40 ? "🥉" : "📚";
  const msg =
    pct === 100 ? "Perfeito! Você domina o conceito." :
      pct >= 80 ? "Muito bom! Quase lá." :
        pct >= 60 ? "Bom! Mas vale rever alguns conceitos." :
          pct >= 40 ? "Continue estudando — você vai chegar lá!" :
            "Hora de revisitar a apresentação!";

  return (
    <div className="screen result-screen">
      <div className="result-hero">
        <span className="result-medal">{medal}</span>
        <h2 className="result-name">{name}</h2>
        <div className="result-score-wrap">
          <span className="result-big">{score}</span>
          <span className="result-denom">/ {answers.length} corretas</span>
        </div>
        <p className="result-msg">{msg}</p>
      </div>

      <div className="answers-grid">
        {answers.map((a, i) => {
          const ok = a.chosen === a.scenario.answer;
          return (
            <div key={i} className={`ans-item ${ok ? "ans-ok" : "ans-ko"}`}>
              <div className="ans-top">
                <span className="ans-icon">{ok ? "✓" : "✕"}</span>
                <span className="ans-emoji">{a.scenario.emoji}</span>
                <span className={`ans-badge ${a.scenario.answer ? "badge-yes" : "badge-no"}`}>
                  {a.scenario.answer ? "Ubíquo" : "Não Ubíquo"}
                </span>
              </div>
              <p className="ans-text">{a.scenario.text}</p>
              <p className="ans-just">{a.scenario.justification}</p>
            </div>
          );
        })}
      </div>

      <button className="btn-primary btn-retry" onClick={onRetry}>
        Jogar Novamente
      </button>
    </div>
  );
}
