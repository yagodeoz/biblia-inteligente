import { useState } from 'react';
import ErrorMessage from '../components/ErrorMessage';
import Loading from '../components/Loading';
import Section from '../components/Section';
import VerseCard from '../components/VerseCard';
import { useApi } from '../hooks/useApi';

interface SearchResult {
  osis_id: string;
  book: string;
  chapter: number;
  verse: number;
  text: string;
  testament: string;
}

export default function Search() {
  const [query, setQuery] = useState('');
  const [limit, setLimit] = useState(50);
  const { data: results, loading, error, execute } = useApi<SearchResult[]>();

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (query.trim().length < 2) {
      alert('Por favor ingresa al menos 2 caracteres');
      return;
    }
    await execute(`/search?q=${encodeURIComponent(query)}&limit=${limit}`);
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      <Section
        title="Buscar en la Biblia"
        subtitle="Busca palabras o frases en toda la Biblia RVR1909"
      >
        <div className="card mb-8">
          <form onSubmit={handleSearch} className="space-y-4">
            <div>
              <label htmlFor="query" className="block text-sm font-medium mb-2">
                Término de búsqueda
              </label>
              <input
                id="query"
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Ejemplo: amor, fe, salvación..."
                className="input"
                autoFocus
              />
            </div>

            <div>
              <label htmlFor="limit" className="block text-sm font-medium mb-2">
                Número de resultados: {limit}
              </label>
              <input
                id="limit"
                type="range"
                min="10"
                max="200"
                step="10"
                value={limit}
                onChange={(e) => setLimit(Number(e.target.value))}
                className="w-full"
              />
              <div className="flex justify-between text-xs text-gray-500 mt-1">
                <span>10</span>
                <span>200</span>
              </div>
            </div>

            <button
              type="submit"
              disabled={loading || query.trim().length < 2}
              className="btn btn-primary w-full disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Buscando...' : '🔍 Buscar'}
            </button>
          </form>
        </div>

        {loading && <Loading />}

        {error && <ErrorMessage message={error} />}

        {results && results.length > 0 && (
          <>
            <div className="mb-6 text-gray-600 dark:text-gray-400">
              Se encontraron <strong>{results.length}</strong> versículos con "{query}"
            </div>
            <div className="grid md:grid-cols-2 gap-6">
              {results.map((result) => (
                <VerseCard key={result.osis_id} verse={result} />
              ))}
            </div>
          </>
        )}

        {results && results.length === 0 && (
          <div className="card text-center py-12">
            <span className="text-5xl mb-4 block">🔍</span>
            <h3 className="text-xl font-semibold mb-2">No se encontraron resultados</h3>
            <p className="text-gray-600 dark:text-gray-400">
              Intenta con otros términos de búsqueda
            </p>
          </div>
        )}

        {!results && !loading && !error && (
          <div className="card text-center py-12">
            <span className="text-5xl mb-4 block">📖</span>
            <h3 className="text-xl font-semibold mb-2">Comienza a buscar</h3>
            <p className="text-gray-600 dark:text-gray-400">
              Ingresa una palabra o frase para buscar en toda la Biblia
            </p>
          </div>
        )}
      </Section>
    </div>
  );
}


