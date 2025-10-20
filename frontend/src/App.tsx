import { Route, BrowserRouter as Router, Routes } from 'react-router-dom';
import Navbar from './components/Navbar';
import Home from './pages/Home';
import Mysteries from './pages/Mysteries';
import Prophecies from './pages/Prophecies';
import Search from './pages/Search';
import Sermon from './pages/Sermon';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50 dark:bg-gray-900">
        <Navbar />
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/search" element={<Search />} />
          <Route path="/sermon" element={<Sermon />} />
          <Route path="/mysteries" element={<Mysteries />} />
          <Route path="/prophecies" element={<Prophecies />} />
        </Routes>
        
        {/* Footer */}
        <footer className="border-t border-gray-200 dark:border-gray-800 mt-16">
          <div className="max-w-7xl mx-auto px-4 py-8">
            <div className="text-center text-gray-600 dark:text-gray-400">
              <p className="mb-2">
                📖 <strong>Biblia Inteligente</strong> - Biblia RVR1909 con IA
              </p>
              <p className="text-sm">
                Una herramienta para el estudio bíblico enriquecido con inteligencia artificial
              </p>
            </div>
          </div>
        </footer>
      </div>
    </Router>
  );
}

export default App;


