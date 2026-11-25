
import { useRef, useState } from 'react';
import './App.css';

function App() {
  const wpisRef = useRef(null)
  const [wpisy, setWpisy] = useState([]);

  const handleSubmit = (e) => {
    e.preventDefault();
    console.log(wpisRef.current.value)
    setWpisy([...wpisy, wpisRef.current.value])
    console.log(wpisy)
  }


  return (
    <>
      <form onSubmit={handleSubmit}>
        <label for="wpis">wpis</label>
        <textarea name="wpis" id="wpis" ref={wpisRef}></textarea>
        <button>Send</button>
      </form>

      

    </>
  );
}

export default App;
