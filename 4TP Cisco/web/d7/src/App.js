import logo from './logo.svg';
import './App.css';

function App() {

  const lekcje = [
    {id: 1, title: "Komponenty", przerobione: true},
    {id: 2, title: "useState()", przerobione: true},
    {id: 3, title: "useRef()", przerobione: true},
    {id: 4, title: "Metoda .map()", przerobione: false}
  ]
  return (
    <>
    <ul>

    {lekcje.map((lekcja) => (
      <li key={lekcja.id}>
        {lekcja.title} {lekcja.przerobione ? "(❁´◡`❁)" : "(┬┬﹏┬┬)"}
      </li>
    ))}

    </ul>
    </>
  );
}

export default App;
