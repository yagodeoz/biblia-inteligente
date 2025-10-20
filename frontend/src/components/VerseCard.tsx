interface Verse {
  osis_id?: string;
  book: string;
  chapter: number;
  verse: number;
  text: string;
  testament?: string;
}

interface VerseCardProps {
  verse: Verse;
  showTestament?: boolean;
}

export default function VerseCard({ verse, showTestament = true }: VerseCardProps) {
  return (
    <div className="card hover:shadow-lg transition-shadow duration-200">
      <div className="flex items-start justify-between mb-3">
        <div className="flex items-center space-x-2">
          <h3 className="text-lg font-semibold text-primary-600 dark:text-primary-400">
            {verse.book} {verse.chapter}:{verse.verse}
          </h3>
          {showTestament && verse.testament && (
            <span className={verse.testament === 'AT' ? 'badge badge-at' : 'badge badge-nt'}>
              {verse.testament}
            </span>
          )}
        </div>
        {verse.osis_id && (
          <button
            onClick={() => navigator.clipboard.writeText(`${verse.book} ${verse.chapter}:${verse.verse}`)}
            className="text-gray-400 hover:text-gray-600 dark:hover:text-gray-300 transition-colors"
            title="Copiar referencia"
          >
            📋
          </button>
        )}
      </div>
      <p className="text-gray-700 dark:text-gray-300 leading-relaxed">
        {verse.text}
      </p>
    </div>
  );
}


