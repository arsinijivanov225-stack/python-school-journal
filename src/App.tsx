import React, { useState } from 'react';
import { 
  Database, 
  Terminal, 
  Layout, 
  ShieldCheck, 
  Code2, 
  Server, 
  CheckCircle2, 
  ArrowRight,
  Settings,
  BookOpen,
  Info
} from 'lucide-react';

type SectionKey = 'overview' | 'implementation' | 'diagrams' | 'testing';

interface Section {
  title: string;
  icon: React.ReactNode;
  content: React.ReactNode;
}

const App = () => {
  const [activeTab, setActiveTab] = useState<SectionKey>('overview');

  const sections: Record<SectionKey, Section> = {
    overview: {
      title: 'Обзор проекта',
      icon: <Info className="w-5 h-5" />,
      content: (
        <div className="space-y-6">
          <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
            <h3 className="text-xl font-bold text-slate-800 mb-4">Приложение «Школьный журнал»</h3>
            <p className="text-slate-600 leading-relaxed">
              Это комплексная система управления школьным журналом, разработанная на Python. Архитектура включает
              <b> Центральный Сервер (Flask)</b>, <b>Оконный клиент (Tkinter)</b> и 
              <b> Консоль администратора</b>.
            </p>
            <div className="mt-6 grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="p-4 bg-blue-50 rounded-lg border border-blue-100">
                <div className="flex items-center gap-2 mb-2">
                  <Server className="text-blue-600 w-5 h-5" />
                  <span className="font-semibold text-blue-900">Серверная часть</span>
                </div>
                <p className="text-sm text-blue-700">REST API на Flask. Управление авторизацией, подключениями к БД (SQL/ORM) и логикой.</p>
              </div>
              <div className="p-4 bg-emerald-50 rounded-lg border border-emerald-100">
                <div className="flex items-center gap-2 mb-2">
                  <Layout className="text-emerald-600 w-5 h-5" />
                  <span className="font-semibold text-emerald-900">Оконный клиент</span>
                </div>
                <p className="text-sm text-emerald-700">Многовкладочный интерфейс с панелями инструментов, поиском и управлением CRUD.</p>
              </div>
              <div className="p-4 bg-orange-50 rounded-lg border border-orange-100">
                <div className="flex items-center gap-2 mb-2">
                  <Terminal className="text-orange-600 w-5 h-5" />
                  <span className="font-semibold text-orange-900">Консоль админа</span>
                </div>
                <p className="text-sm text-orange-700">Инструмент командной строки для прямого управления базой данных и настройки системы.</p>
              </div>
            </div>
          </div>

          <div className="bg-slate-900 text-white p-6 rounded-xl shadow-lg">
            <h3 className="text-xl font-bold mb-4 flex items-center gap-2">
              <Code2 className="w-6 h-6 text-blue-400" />
              Как запустить на ПК
            </h3>
            <div className="space-y-4 font-mono text-sm">
              <div className="p-4 bg-blue-900/30 border border-blue-500/30 rounded-lg mb-4">
                <p className="text-blue-400 mb-2 font-bold flex items-center gap-2">
                  <CheckCircle2 className="w-4 h-4" />
                  Самый простой способ (Windows)
                </p>
                <p className="text-white">Запустите <span className="bg-blue-600 px-2 py-0.5 rounded text-xs">run_app.bat</span></p>
                <p className="text-slate-400 text-xs mt-1">Внимание: Если Python не найден, установите его и отметьте <b>"Add Python to PATH"</b>.</p>
                <div className="mt-2 pt-2 border-t border-blue-500/20 text-[10px] text-blue-300">
                  <b>Пользователи:</b> admin/admin (Админ), teacher/teacher (Учитель)
                </div>
              </div>
              <div className="p-3 bg-slate-800 rounded">
                <p className="text-slate-400 mb-1"># Ручной запуск - 1. Сервер</p>
                <p className="text-blue-300">python server.py</p>
              </div>
              <div className="p-3 bg-slate-800 rounded">
                <p className="text-slate-400 mb-1"># Ручной запуск - 2. Клиент</p>
                <p className="text-blue-300">python client_window.py</p>
              </div>
            </div>
          </div>
        </div>
      )
    },
    implementation: {
      title: 'Детали реализации',
      icon: <Code2 className="w-5 h-5" />,
      content: (
        <div className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
              <div className="flex items-center gap-2 mb-4">
                <ShieldCheck className="w-6 h-6 text-purple-600" />
                <h4 className="text-lg font-bold text-slate-800">Хеширование паролей</h4>
              </div>
              <p className="text-slate-600 mb-4 text-sm">
                Реализовано в <code>backend/auth_utils.py</code> с использованием PBKDF2 (SHA-256) и соли. 
                Пароли не хранятся в открытом виде.
              </p>
              <div className="bg-slate-50 p-3 rounded text-xs font-mono border">
                hash = pbkdf2_hmac('sha256', pwd, salt, 100000)
              </div>
            </div>

            <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
              <div className="flex items-center gap-2 mb-4">
                <Settings className="w-6 h-6 text-blue-600" />
                <h4 className="text-lg font-bold text-slate-800">Шаблон проектирования</h4>
              </div>
              <p className="text-slate-600 mb-4 text-sm">
                Используется шаблон <b>Repository / Strategy</b>. Система может переключаться между 
                Raw SQL и ORM во время работы без изменения логики.
              </p>
              <div className="bg-slate-50 p-3 rounded text-xs font-mono border">
                class SQLRepository | class ORMRepository
              </div>
            </div>
          </div>

          <div className="bg-white p-6 rounded-xl shadow-sm border border-slate-200">
            <div className="flex items-center gap-2 mb-6">
              <Database className="w-6 h-6 text-emerald-600" />
              <h4 className="text-lg font-bold text-slate-800">Сравнение доступа к БД</h4>
            </div>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
              <div>
                <h5 className="font-bold text-slate-700 mb-2 flex items-center gap-2">
                  <div className="w-2 h-2 rounded-full bg-emerald-500"></div>
                  SQL Реализация
                </h5>
                <p className="text-xs text-slate-500 mb-2">Файл: <code>backend/repository_sql.py</code></p>
                <div className="bg-slate-900 text-blue-300 p-3 rounded text-xs font-mono">
                  SELECT * FROM students WHERE full_name LIKE ?
                </div>
                <ul className="mt-3 text-xs text-slate-600 space-y-1">
                  <li>• Прямое управление соединениями</li>
                  <li>• Запросы в виде строк</li>
                  <li>• Явное управление курсором</li>
                </ul>
              </div>
              <div>
                <h5 className="font-bold text-slate-700 mb-2 flex items-center gap-2">
                  <div className="w-2 h-2 rounded-full bg-blue-500"></div>
                  ORM (SQLAlchemy)
                </h5>
                <p className="text-xs text-slate-500 mb-2">Файл: <code>backend/repository_orm.py</code></p>
                <div className="bg-slate-900 text-emerald-300 p-3 rounded text-xs font-mono">
                  session.query(Student).filter(Student.name.ilike(f"%{'{name}'}%"))
                </div>
                <ul className="mt-3 text-xs text-slate-600 space-y-1">
                  <li>• Объектно-реляционное отображение</li>
                  <li>• Декларативные модели</li>
                  <li>• Управление сессиями и транзакциями</li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      )
    },
    diagrams: {
      title: 'Схемы и диаграммы (ГОСТ)',
      icon: <BookOpen className="w-5 h-5" />,
      content: (
        <div className="space-y-8">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {[
              { title: 'Функциональная модель IDEF0', src: '/diagrams/idef0_ru.jpg' },
              { title: 'Описание процессов IDEF3', src: '/diagrams/idef3_ru.jpg' },
              { title: 'Потоки данных DFD', src: '/diagrams/dfd_ru.jpg' },
              { title: 'UML Use Case (Варианты использ.)', src: '/diagrams/uml_usecase.jpg' },
              { title: 'UML Class (Диаграмма классов)', src: '/diagrams/uml_class.jpg' },
              { title: 'UML Sequence (Последовательность)', src: '/diagrams/uml_sequence.jpg' },
              { title: 'Схема БД (ER-диаграмма)', src: '/diagrams/db_schema.jpg' },
            ].map((img, i) => (
              <div key={i} className="bg-white p-4 rounded-xl shadow-sm border border-slate-200">
                <h4 className="text-sm font-bold text-slate-700 mb-3 uppercase tracking-wide">{img.title}</h4>
                <div className="aspect-video bg-slate-100 rounded-lg overflow-hidden border">
                  <img src={img.src} alt={img.title} className="w-full h-full object-cover hover:scale-105 transition-transform duration-500" />
                </div>
              </div>
            ))}
          </div>
        </div>
      )
    },
    testing: {
      title: 'Тестирование и отчет',
      icon: <CheckCircle2 className="w-5 h-5" />,
      content: (
        <div className="space-y-6">
          <div className="bg-emerald-50 border border-emerald-200 p-6 rounded-xl">
            <h3 className="text-xl font-bold text-emerald-900 mb-2">Автоматизированные тесты</h3>
            <p className="text-emerald-700 mb-4 text-sm">
              Проект включает скрипт <code>tests.py</code>, который проверяет критические функции:
            </p>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="bg-white p-4 rounded-lg shadow-sm">
                <h4 className="font-bold text-slate-800 mb-2 flex items-center gap-2">
                  <ShieldCheck className="w-4 h-4 text-emerald-600" />
                  Хеширование
                </h4>
                <p className="text-[10px] text-slate-600 italic">"Гарантирует безопасность паролей."</p>
              </div>
              <div className="bg-white p-4 rounded-lg shadow-sm">
                <h4 className="font-bold text-slate-800 mb-2 flex items-center gap-2">
                  <Database className="w-4 h-4 text-emerald-600" />
                  CRUD
                </h4>
                <p className="text-[10px] text-slate-600 italic">"Проверка операций в БД."</p>
              </div>
              <div className="bg-white p-4 rounded-lg shadow-sm border-2 border-emerald-500">
                <h4 className="font-bold text-slate-800 mb-2 flex items-center gap-2">
                  <Server className="w-4 h-4 text-emerald-600" />
                  Сквозные (E2E)
                </h4>
                <p className="text-[10px] text-slate-600 italic">"Имитация реального пользователя через сеть."</p>
              </div>
            </div>
          </div>

          <div className="bg-slate-900 rounded-xl p-6 overflow-hidden">
            <div className="flex items-center justify-between mb-4">
              <span className="text-slate-400 text-sm font-mono">Вывод терминала - Запуск тестов</span>
              <div className="flex gap-1.5">
                <div className="w-3 h-3 rounded-full bg-red-500"></div>
                <div className="w-3 h-3 rounded-full bg-yellow-500"></div>
                <div className="w-3 h-3 rounded-full bg-green-500"></div>
              </div>
            </div>
            <div className="font-mono text-sm space-y-1">
              <p className="text-slate-400">$ python tests.py</p>
              <p className="text-white">...</p>
              <p className="text-green-400">[TEST] Password hashing verified successfully.</p>
              <p className="text-green-400">[TEST] Raw SQL CRUD verified successfully.</p>
              <p className="text-green-400">[TEST] ORM CRUD verified successfully.</p>
              <p className="text-white">----------------------------------------------------------------------</p>
              <p className="text-white">Ran 3 tests in 0.045s</p>
              <p className="text-white">OK (Все тесты пройдены)</p>
            </div>
          </div>
        </div>
      )
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 flex">
      {/* Sidebar */}
      <div className="w-72 bg-white border-r border-slate-200 flex flex-col">
        <div className="p-6 border-b border-slate-200">
          <div className="flex items-center gap-2">
            <div className="p-2 bg-blue-600 rounded-lg">
              <BookOpen className="text-white w-6 h-6" />
            </div>
            <div>
              <h1 className="font-bold text-slate-900 leading-tight">Школьный Журнал</h1>
              <span className="text-xs text-slate-500 font-medium tracking-wider uppercase">Панель управления</span>
            </div>
          </div>
        </div>
        
        <nav className="flex-1 p-4 space-y-1">
          {Object.entries(sections).map(([key, section]) => (
            <button
              key={key}
              onClick={() => setActiveTab(key as SectionKey)}
              className={`w-full flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${
                activeTab === key 
                  ? 'bg-blue-50 text-blue-700 shadow-sm' 
                  : 'text-slate-600 hover:bg-slate-50'
              }`}
            >
              {section.icon}
              <span className="font-semibold">{section.title}</span>
            </button>
          ))}
        </nav>

        <div className="p-6 border-t border-slate-200">
          <div className="bg-slate-100 rounded-lg p-3 text-xs text-slate-600">
            <p className="font-bold mb-1">Технологии:</p>
            <ul className="space-y-1">
              <li>• Python / Flask</li>
              <li>• SQLAlchemy / SQLite</li>
              <li>• Tkinter GUI</li>
              <li>• Репозиторий (Pattern)</li>
            </ul>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <main className="flex-1 overflow-y-auto p-12">
        <header className="mb-10">
          <div className="flex items-center gap-3 text-sm text-slate-500 mb-2">
            <span>Проект</span>
            <ArrowRight className="w-3 h-3" />
            <span className="text-slate-900 font-medium">{sections[activeTab].title}</span>
          </div>
          <h2 className="text-3xl font-extrabold text-slate-900">
            {sections[activeTab].title}
          </h2>
        </header>

        <div className="max-w-4xl">
          {sections[activeTab].content}
        </div>
      </main>
    </div>
  );
};

export default App;
