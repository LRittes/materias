# Ubíquo ou Não? — Quiz de Computação Ubíqua

## Estrutura
```
ubicomp-quiz/
├── src/
│   ├── App.jsx            ← Componente principal + telas
│   ├── App.css            ← Todos os estilos
│   ├── scenarios.js       ← 30 cenários do jogo
│   └── main.jsx           ← Entry point React
├── index.html
├── package.json
├── vite.config.js
└── google-apps-script.js  ← Cole no Google Apps Script
```

## 1. Rodar localmente
```bash
npm install
npm run dev
# http://localhost:5173
```

## 2. Google Sheets
1. Acesse script.google.com → Novo projeto
2. Cole o conteúdo de google-apps-script.js
3. Implantar → Nova implantação → App da Web → Qualquer pessoa
4. Copie a URL gerada
5. Cole em src/App.jsx linha 5: GOOGLE_SCRIPT_URL = "SUA_URL"

## 3. Deploy Vercel
```bash
npm install -g vercel
vercel login
vercel --prod
```
Alternativa: npm run build → arraste /dist em app.netlify.com/drop

## 4. Adicionar imagens
Em scenarios.js adicione: image: "/images/arquivo.jpg"
Em public/ crie a pasta images/ e coloque as imagens lá.
Ajuste App.jsx QuizScreen para renderizar <img> quando scenario.image existir.

## 5. Checklist
- [ ] GOOGLE_SCRIPT_URL preenchida em App.jsx
- [ ] npm run build sem erros
- [ ] Deploy feito e URL testada no celular
- [ ] Planilha Google Sheets aberta para acompanhar ao vivo
