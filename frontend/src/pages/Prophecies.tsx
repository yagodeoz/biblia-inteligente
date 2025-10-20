import { useEffect, useState } from 'react';
import ErrorMessage from '../components/ErrorMessage';
import Loading from '../components/Loading';
import Section from '../components/Section';
import { useApi } from '../hooks/useApi';

interface ProphecyResponse {
  topic: string;
  explanation: string;
  passages: string[];
  interpretations: string[];
  disclaimer: string;
}

interface ProphecyTopic {
  topic: string;
  title: string;
  description: string;
}

export default function Prophecies() {
  const [selectedTopic, setSelectedTopic] = useState('');
  const { data: prophecy, loading, error, execute } = useApi<ProphecyResponse>();
  const { data: topics, execute: fetchTopics } = useApi<{ topics: ProphecyTopic[] }>();

  useEffect(() => {
    fetchTopics('/prophecy/topics');
  }, []);

  const handleExplore = async (topic: string) => {
    setSelectedTopic(topic);
    await execute(`/prophecy?topic=${encodeURIComponent(topic)}`);
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <Section
        title="Profecías Bíblicas"
        subtitle="Explora temas proféticos desde múltiples perspectivas interpretativas"
      >
        {/* Disclaimer Banner */}
        <div className="card bg-amber-50 dark:bg-amber-900/20 border-amber-300 dark:border-amber-800 mb-8">
          <div className="flex items-start space-x-3">
            <span className="text-2xl">⚠️</span>
            <div>
              <h3 className="font-semibold text-amber-900 dark:text-amber-300 mb-1">
                Aviso Importante
              </h3>
              <p className="text-amber-800 dark:text-amber-400 text-sm">
                Las interpretaciones proféticas varían entre diferentes tradiciones cristianas.
                Este contenido es informativo y presenta múltiples perspectivas sin ser dogmático.
                No se establecen fechas ni se afirman cumplimientos específicos.
              </p>
            </div>
          </div>
        </div>

        {/* Prophecy Topics Grid */}
        {topics && (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
            {topics.topics.map((item) => (
              <button
                key={item.topic}
                onClick={() => handleExplore(item.topic)}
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
              if (selectedTopic.trim()) handleExplore(selectedTopic);
            }}
            className="space-y-4"
          >
            <div>
              <label htmlFor="topic" className="block text-sm font-medium mb-2">
                O ingresa tu propio tema profético
              </label>
              <input
                id="topic"
                type="text"
                value={selectedTopic}
                onChange={(e) => setSelectedTopic(e.target.value)}
                placeholder="Ejemplo: anticristo, arrebatamiento, milenio..."
                className="input"
              />
            </div>
            <button
              type="submit"
              disabled={loading || !selectedTopic.trim()}
              className="btn btn-primary w-full disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Analizando...' : '📜 Explorar Profecía'}
            </button>
          </form>
        </div>

        {loading && <Loading />}

        {error && <ErrorMessage message={error} />}

        {prophecy && (
          <div className="space-y-6">
            {/* Topic Title */}
            <div className="card bg-indigo-50 dark:bg-indigo-900/20">
              <h2 className="text-3xl font-bold text-indigo-800 dark:text-indigo-300">
                {prophecy.topic}
              </h2>
            </div>

            {/* Explanation */}
            <div className="card">
              <h3 className="text-2xl font-semibold mb-4">Análisis Temático</h3>
              <div className="prose dark:prose-invert max-w-none">
                <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line">
                  {prophecy.explanation}
                </p>
              </div>
            </div>

            {/* Biblical Passages */}
            {prophecy.passages && prophecy.passages.length > 0 && (
              <div className="card">
                <h3 className="text-2xl font-semibold mb-4">Pasajes Proféticos</h3>
                <div className="flex flex-wrap gap-2">
                  {prophecy.passages.map((passage, index) => (
                    <span
                      key={index}
                      className="badge bg-purple-100 text-purple-800 dark:bg-purple-900 dark:text-purple-200 px-3 py-1"
                    >
                      {passage}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Interpretations */}
            {prophecy.interpretations && prophecy.interpretations.length > 0 && (
              <div className="card bg-green-50 dark:bg-green-900/20">
                <h3 className="text-2xl font-semibold mb-4">Perspectivas Interpretativas</h3>
                <ul className="space-y-3">
                  {prophecy.interpretations.map((interpretation, index) => (
                    <li key={index} className="flex items-start">
                      <span className="mr-3 text-green-600 dark:text-green-400 font-bold">
                        {index + 1}.
                      </span>
                      <p className="text-gray-700 dark:text-gray-300 flex-1">
                        {interpretation}
                      </p>
                    </li>
                  ))}
                </ul>
              </div>
            )}

            {/* Disclaimer */}
            <div className="card bg-amber-50 dark:bg-amber-900/20 border-amber-300 dark:border-amber-800">
              <p className="text-amber-800 dark:text-amber-300 text-sm italic">
                <strong>Nota:</strong> {prophecy.disclaimer}
              </p>
            </div>
          </div>
        )}

        {!prophecy && !loading && !error && (
          <div className="card text-center py-12">
            <span className="text-5xl mb-4 block">📜</span>
            <h3 className="text-xl font-semibold mb-2">Selecciona un tema profético</h3>
            <p className="text-gray-600 dark:text-gray-400">
              Elige un tema de arriba o ingresa tu propio tema profético para explorar
            </p>
          </div>
        )}
      </Section>
    </div>
  );
}


