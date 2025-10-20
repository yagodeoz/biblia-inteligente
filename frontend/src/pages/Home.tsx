import { useEffect } from 'react';
import { Link } from 'react-router-dom';
import ErrorMessage from '../components/ErrorMessage';
import Loading from '../components/Loading';
import Section from '../components/Section';
import VerseCard from '../components/VerseCard';
import { useApi } from '../hooks/useApi';

interface Verse {
  osis_id: string;
  book: string;
  chapter: number;
  verse: number;
  text: string;
  testament: string;
}

export default function Home() {
  const { data: verses, loading, error, execute } = useApi<Verse[]>();

  useEffect(() => {
    execute('/bible/random?count=5');
  }, []);

  const features = [
    {
      icon: '🔍',
      title: 'Buscar',
      description: 'Busca cualquier palabra o frase en toda la Biblia RVR1909',
      link: '/search',
      color: 'bg-blue-100 dark:bg-blue-900/30',
    },
    {
      icon: '✝️',
      title: 'Prédicas',
      description: 'Genera prédicas personalizadas con IA sobre cualquier tema bíblico',
      link: '/sermon',
      color: 'bg-purple-100 dark:bg-purple-900/30',
    },
    {
      icon: '🔮',
      title: 'Misterios',
      description: 'Explora temas profundos y misterios de la Biblia con ayuda de IA',
      link: '/mysteries',
      color: 'bg-green-100 dark:bg-green-900/30',
    },
    {
      icon: '📜',
      title: 'Profecías',
      description: 'Estudia profecías bíblicas con diferentes perspectivas interpretativas',
      link: '/prophecies',
      color: 'bg-amber-100 dark:bg-amber-900/30',
    },
  ];

  return (
    <div className="max-w-7xl mx-auto px-4 py-8">
      {/* Hero Section */}
      <div className="text-center mb-16">
        <h1 className="text-5xl md:text-6xl font-bold text-gray-900 dark:text-white mb-4">
          Biblia Inteligente
        </h1>
        <p className="text-xl text-gray-600 dark:text-gray-400 max-w-3xl mx-auto">
          Explora las Escrituras con herramientas de IA. Busca versículos, genera prédicas,
          descubre misterios y estudia profecías.
        </p>
      </div>

      {/* Features Grid */}
      <Section title="¿Qué puedes hacer?" subtitle="Explora las capacidades de la plataforma">
        <div className="grid md:grid-cols-2 gap-6">
          {features.map((feature) => (
            <Link
              key={feature.title}
              to={feature.link}
              className="card hover:shadow-xl transition-all duration-200 hover:-translate-y-1"
            >
              <div className={`inline-flex items-center justify-center w-16 h-16 rounded-lg ${feature.color} mb-4`}>
                <span className="text-3xl">{feature.icon}</span>
              </div>
              <h3 className="text-2xl font-semibold mb-2">{feature.title}</h3>
              <p className="text-gray-600 dark:text-gray-400">{feature.description}</p>
            </Link>
          ))}
        </div>
      </Section>

      {/* Random Verses */}
      <Section
        title="Versículos del día"
        subtitle="Versículos aleatorios para inspirarte"
      >
        {loading && <Loading />}
        {error && <ErrorMessage message={error} onRetry={() => execute('/bible/random?count=5')} />}
        {verses && (
          <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
            {verses.map((verse) => (
              <VerseCard key={verse.osis_id} verse={verse} />
            ))}
          </div>
        )}
      </Section>

      {/* Info Section */}
      <div className="card bg-primary-50 dark:bg-primary-900/20 border-primary-200 dark:border-primary-800 mt-12">
        <h3 className="text-2xl font-semibold mb-3">📖 Sobre esta plataforma</h3>
        <p className="text-gray-700 dark:text-gray-300 mb-4">
          Esta aplicación utiliza la Biblia Reina-Valera 1909 (dominio público) combinada con
          inteligencia artificial para ofrecer una experiencia de estudio bíblico enriquecida.
        </p>
        <ul className="space-y-2 text-gray-700 dark:text-gray-300">
          <li className="flex items-start">
            <span className="mr-2">✓</span>
            <span>Texto completo de la Biblia RVR1909</span>
          </li>
          <li className="flex items-start">
            <span className="mr-2">✓</span>
            <span>Búsqueda instantánea en toda la Escritura</span>
          </li>
          <li className="flex items-start">
            <span className="mr-2">✓</span>
            <span>Generación de prédicas con IA</span>
          </li>
          <li className="flex items-start">
            <span className="mr-2">✓</span>
            <span>Exploración de temas teológicos profundos</span>
          </li>
          <li className="flex items-start">
            <span className="mr-2">✓</span>
            <span>Análisis profético desde múltiples perspectivas</span>
          </li>
        </ul>
      </div>
    </div>
  );
}


