import { useEffect, useState } from 'react';
import ErrorMessage from '../components/ErrorMessage';
import Loading from '../components/Loading';
import Section from '../components/Section';
import { useApi } from '../hooks/useApi';

interface MysteryResponse {
  theme: string;
  explanation: string;
  passages: string[];
  interpretations?: string;
}

interface MysteryCard {
  theme: string;
  title: string;
  description: string;
}

export default function Mysteries() {
  const [selectedTheme, setSelectedTheme] = useState('');
  const { data: mystery, loading, error, execute } = useApi<MysteryResponse>();
  const { data: suggestions, execute: fetchSuggestions } = useApi<{ suggestions: MysteryCard[] }>();

  useEffect(() => {
    fetchSuggestions('/mystery/suggestions');
  }, []);

  const handleExplore = async (theme: string) => {
    setSelectedTheme(theme);
    await execute(`/mystery?theme=${encodeURIComponent(theme)}`);
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <Section
        title="Misterios de la Biblia"
        subtitle="Explora temas profundos y simbólicos de las Escrituras"
      >
        {/* Mystery Suggestions Grid */}
        {suggestions && (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
            {suggestions.suggestions.map((item) => (
              <button
                key={item.theme}
                onClick={() => handleExplore(item.theme)}
                className="card hover:shadow-xl transition-all duration-200 hover:-translate-y-1 text-left"
              >
                <h3 className="text-xl font-semibold mb-2 text-primary-600 dark:text-primary-400">
                  {item.title}
                </h3>
                <p className="text-gray-600 dark:text-gray-400 text-sm">
                  {item.description}
                </p>
              </button>
            ))}
          </div>
        )}

        {/* Custom Input */}
        <div className="card mb-8">
          <form
            onSubmit={(e) => {
              e.preventDefault();
              if (selectedTheme.trim()) handleExplore(selectedTheme);
            }}
            className="space-y-4"
          >
            <div>
              <label htmlFor="theme" className="block text-sm font-medium mb-2">
                O ingresa tu propio tema
              </label>
              <input
                id="theme"
                type="text"
                value={selectedTheme}
                onChange={(e) => setSelectedTheme(e.target.value)}
                placeholder="Ejemplo: el arca del pacto, los querubines..."
                className="input"
              />
            </div>
            <button
              type="submit"
              disabled={loading || !selectedTheme.trim()}
              className="btn btn-primary w-full disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Explorando...' : '🔮 Explorar Misterio'}
            </button>
          </form>
        </div>

        {loading && <Loading />}

        {error && <ErrorMessage message={error} />}

        {mystery && (
          <div className="space-y-6">
            {/* Theme Title */}
            <div className="card bg-purple-50 dark:bg-purple-900/20">
              <h2 className="text-3xl font-bold text-purple-800 dark:text-purple-300">
                {mystery.theme}
              </h2>
            </div>

            {/* Explanation */}
            <div className="card">
              <h3 className="text-2xl font-semibold mb-4">Explicación</h3>
              <div className="prose dark:prose-invert max-w-none">
                <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line">
                  {mystery.explanation}
                </p>
              </div>
            </div>

            {/* Biblical Passages */}
            {mystery.passages && mystery.passages.length > 0 && (
              <div className="card">
                <h3 className="text-2xl font-semibold mb-4">Pasajes Relacionados</h3>
                <div className="flex flex-wrap gap-2">
                  {mystery.passages.map((passage, index) => (
                    <span
                      key={index}
                      className="badge bg-primary-100 text-primary-800 dark:bg-primary-900 dark:text-primary-200 px-3 py-1"
                    >
                      {passage}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Interpretations */}
            {mystery.interpretations && (
              <div className="card bg-blue-50 dark:bg-blue-900/20">
                <h3 className="text-2xl font-semibold mb-4">Diferentes Interpretaciones</h3>
                <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line">
                  {mystery.interpretations}
                </p>
              </div>
            )}
          </div>
        )}

        {!mystery && !loading && !error && (
          <div className="card text-center py-12">
            <span className="text-5xl mb-4 block">🔮</span>
            <h3 className="text-xl font-semibold mb-2">Selecciona un misterio</h3>
            <p className="text-gray-600 dark:text-gray-400">
              Elige un tema de arriba o ingresa tu propio misterio para explorar
            </p>
          </div>
        )}
      </Section>
    </div>
  );
}


