import { useState } from 'react';
import ErrorMessage from '../components/ErrorMessage';
import Loading from '../components/Loading';
import Section from '../components/Section';
import VerseCard from '../components/VerseCard';
import { useApi } from '../hooks/useApi';

interface SermonPoint {
  title: string;
  content: string;
  verses: string[];
}

interface Verse {
  book: string;
  chapter: number;
  verse: number;
  text: string;
  testament: string;
}

interface SermonResponse {
  title: string;
  topic: string;
  introduction: string;
  points: SermonPoint[];
  application: string;
  closing_prayer: string;
  verses_used: Verse[];
}

export default function Sermon() {
  const [topic, setTopic] = useState('');
  const [maxVerses, setMaxVerses] = useState(7);
  const { data: sermon, loading, error, execute } = useApi<SermonResponse>();

  const handleGenerate = async (e: React.FormEvent) => {
    e.preventDefault();
    if (topic.trim().length < 3) {
      alert('Por favor ingresa un tema más específico (mínimo 3 caracteres)');
      return;
    }
    await execute(`/sermon?topic=${encodeURIComponent(topic)}&max_verses=${maxVerses}`, {
      method: 'POST',
    });
  };

  const suggestedTopics = [
    'Fe y confianza en Dios',
    'El amor de Cristo',
    'Perdón y reconciliación',
    'La oración',
    'El Espíritu Santo',
    'Evangelismo y misiones',
    'La segunda venida',
    'Fruto del Espíritu',
  ];

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <Section
        title="Generador de Prédicas"
        subtitle="Genera prédicas personalizadas con IA basadas en la Biblia"
      >
        <div className="card mb-8">
          <form onSubmit={handleGenerate} className="space-y-4">
            <div>
              <label htmlFor="topic" className="block text-sm font-medium mb-2">
                Tema de la prédica
              </label>
              <input
                id="topic"
                type="text"
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                placeholder="Ejemplo: La fe que mueve montañas..."
                className="input"
                autoFocus
              />
            </div>

            <div>
              <label htmlFor="maxVerses" className="block text-sm font-medium mb-2">
                Número de versículos: {maxVerses}
              </label>
              <input
                id="maxVerses"
                type="range"
                min="3"
                max="15"
                step="1"
                value={maxVerses}
                onChange={(e) => setMaxVerses(Number(e.target.value))}
                className="w-full"
              />
              <div className="flex justify-between text-xs text-gray-500 mt-1">
                <span>3</span>
                <span>15</span>
              </div>
            </div>

            <button
              type="submit"
              disabled={loading || topic.trim().length < 3}
              className="btn btn-primary w-full disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Generando prédica...' : '✝️ Generar Prédica'}
            </button>
          </form>

          {/* Suggested Topics */}
          <div className="mt-6">
            <p className="text-sm font-medium mb-2">Temas sugeridos:</p>
            <div className="flex flex-wrap gap-2">
              {suggestedTopics.map((suggested) => (
                <button
                  key={suggested}
                  onClick={() => setTopic(suggested)}
                  className="btn btn-secondary text-sm"
                  type="button"
                >
                  {suggested}
                </button>
              ))}
            </div>
          </div>
        </div>

        {loading && <Loading />}

        {error && <ErrorMessage message={error} />}

        {sermon && (
          <div className="space-y-8">
            {/* Title */}
            <div className="card bg-primary-50 dark:bg-primary-900/20">
              <h2 className="text-3xl font-bold text-primary-800 dark:text-primary-300 mb-2">
                {sermon.title}
              </h2>
              <p className="text-gray-600 dark:text-gray-400">Tema: {sermon.topic}</p>
            </div>

            {/* Introduction */}
            <div className="card">
              <h3 className="text-2xl font-semibold mb-4">Introducción</h3>
              <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line">
                {sermon.introduction}
              </p>
            </div>

            {/* Points */}
            {sermon.points.map((point, index) => (
              <div key={index} className="card">
                <h3 className="text-2xl font-semibold mb-4">
                  {index + 1}. {point.title}
                </h3>
                <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line mb-4">
                  {point.content}
                </p>
                {point.verses.length > 0 && (
                  <div className="text-sm text-gray-600 dark:text-gray-400">
                    <strong>Referencias:</strong> {point.verses.join(', ')}
                  </div>
                )}
              </div>
            ))}

            {/* Application */}
            <div className="card bg-green-50 dark:bg-green-900/20">
              <h3 className="text-2xl font-semibold mb-4">Aplicación Práctica</h3>
              <p className="text-gray-700 dark:text-gray-300 leading-relaxed whitespace-pre-line">
                {sermon.application}
              </p>
            </div>

            {/* Closing Prayer */}
            <div className="card bg-purple-50 dark:bg-purple-900/20">
              <h3 className="text-2xl font-semibold mb-4">Oración Final</h3>
              <p className="text-gray-700 dark:text-gray-300 leading-relaxed italic whitespace-pre-line">
                {sermon.closing_prayer}
              </p>
            </div>

            {/* Verses Used */}
            {sermon.verses_used && sermon.verses_used.length > 0 && (
              <div>
                <h3 className="text-2xl font-semibold mb-4">Versículos Utilizados</h3>
                <div className="grid md:grid-cols-2 gap-6">
                  {sermon.verses_used.map((verse, index) => (
                    <VerseCard key={index} verse={verse} />
                  ))}
                </div>
              </div>
            )}
          </div>
        )}
      </Section>
    </div>
  );
}


