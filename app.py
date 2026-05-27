import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Color Match Cards", page_icon="CARD", layout="centered")

st.title("Color Match Cards")
st.write("A lightweight color-and-number card game. Match by color or value to clear your hand.")

components.html(
    """
    <div class="game-shell">
      <div class="topbar">
        <div>
          <div class="label">Color and number cards</div>
          <h2>Color Match Cards</h2>
        </div>
        <button id="reset">New round</button>
      </div>

      <div id="status" class="status">Match the top card by color or value.</div>
      <div class="table">
        <div>
          <div class="small-label">Top card</div>
          <div id="topCard" class="card"></div>
        </div>
        <div class="scorebox">
          <span>Deck: <b id="deckCount">0</b></span>
          <span>Your cards: <b id="handCount">0</b></span>
          <button id="draw">Draw card</button>
        </div>
      </div>
      <div class="small-label">Your hand</div>
      <div id="hand" class="hand"></div>
    </div>

    <style>
      body { margin: 0; font-family: Inter, Arial, sans-serif; background: #f8fafc; color: #172033; }
      .game-shell { max-width: 820px; margin: 0 auto; padding: 24px; }
      .topbar { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #d6dce8; padding-bottom: 16px; }
      .label, .small-label { color: #0f766e; font-size: 13px; font-weight: 800; text-transform: uppercase; }
      .small-label { margin: 12px 0 8px; }
      h2 { margin: 4px 0 0; font-size: 34px; line-height: 1.05; }
      button { border: 1px solid #cbd5e1; background: white; color: #172033; border-radius: 8px; padding: 10px 14px; font-weight: 800; cursor: pointer; }
      .status { background: #eff6ff; border-left: 4px solid #2563eb; border-radius: 8px; padding: 12px 14px; font-weight: 800; margin: 18px 0; }
      .table { display: grid; grid-template-columns: 180px 1fr; gap: 18px; align-items: end; }
      .scorebox { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
      .scorebox span { background: white; border: 1px solid #d6dce8; border-radius: 8px; padding: 12px; text-align: center; color: #667085; }
      .scorebox b { color: #172033; }
      .hand { display: grid; grid-template-columns: repeat(auto-fit, minmax(92px, 1fr)); gap: 10px; }
      .card { height: 128px; border-radius: 8px; color: white; font-size: 40px; font-weight: 900; display: grid; place-items: center; border: 3px solid rgba(15, 23, 42, 0.25); box-shadow: 0 6px 16px rgba(15, 23, 42, 0.12); }
      .card.playable { cursor: pointer; transform: translateY(0); transition: transform 120ms ease; }
      .card.playable:hover { transform: translateY(-5px); }
      .red { background: #e11d48; }
      .blue { background: #2563eb; }
      .green { background: #16a34a; }
      .gold { background: #d97706; }
      .blocked { opacity: 0.45; }
    </style>

    <script>
      const colors = ["red", "blue", "green", "gold"];
      const values = ["1","2","3","4","5","6","7","8","9"];
      let deck = [];
      let hand = [];
      let topCard = null;

      function makeDeck() {
        const cards = [];
        colors.forEach(color => values.forEach(value => cards.push({color, value})));
        return shuffle(cards);
      }

      function shuffle(array) {
        for (let i = array.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          [array[i], array[j]] = [array[j], array[i]];
        }
        return array;
      }

      function newRound() {
        deck = makeDeck();
        hand = deck.splice(0, 7);
        topCard = deck.shift();
        document.getElementById("status").textContent = "Match the top card by color or value.";
        render();
      }

      function isPlayable(card) {
        return card.color === topCard.color || card.value === topCard.value;
      }

      function play(index) {
        const card = hand[index];
        if (!isPlayable(card)) {
          document.getElementById("status").textContent = "That card does not match the color or value.";
          return;
        }
        topCard = card;
        hand.splice(index, 1);
        if (hand.length === 0) {
          document.getElementById("status").textContent = "You cleared your hand.";
        } else {
          document.getElementById("status").textContent = "Nice play. Keep matching.";
        }
        render();
      }

      function drawCard() {
        if (!deck.length) {
          document.getElementById("status").textContent = "Deck is empty. Start a new round.";
          return;
        }
        hand.push(deck.shift());
        document.getElementById("status").textContent = "Drew one card.";
        render();
      }

      function cardElement(card, index) {
        const el = document.createElement("button");
        const playable = index !== null && isPlayable(card);
        el.className = "card " + card.color + (playable ? " playable" : "") + (index !== null && !playable ? " blocked" : "");
        el.textContent = card.value;
        if (index !== null) el.onclick = () => play(index);
        return el;
      }

      function render() {
        const top = document.getElementById("topCard");
        top.className = "card " + topCard.color;
        top.textContent = topCard.value;

        const handEl = document.getElementById("hand");
        handEl.innerHTML = "";
        hand.forEach((card, index) => handEl.appendChild(cardElement(card, index)));

        document.getElementById("deckCount").textContent = deck.length;
        document.getElementById("handCount").textContent = hand.length;
      }

      document.getElementById("reset").onclick = newRound;
      document.getElementById("draw").onclick = drawCard;
      newRound();
    </script>
    """,
    height=880,
)
