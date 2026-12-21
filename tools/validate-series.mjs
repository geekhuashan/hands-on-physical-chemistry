import { readFile, readdir } from 'node:fs/promises'
import { existsSync } from 'node:fs'
import path from 'node:path'
import process from 'node:process'

const repositoryRoot = process.cwd()
const contentRoot = path.join(repositoryRoot, 'editorial', 'physical-chemistry')
const articlesRoot = path.join(contentRoot, 'articles')
const storyboardsRoot = path.join(contentRoot, 'storyboards')

const forbiddenPatterns = [
  /\/Users\//,
  /\/Volumes\//,
  /127\.0\.0\.1/,
  /SUPABASE_(URL|KEY)/i,
  /\bAPI[_-]?KEY\b/i,
  /\bSECRET\b/i,
  /\bTOKEN\b/i,
]

const articleNames = (await readdir(articlesRoot))
  .filter((name) => /^pcx-\d{3}\.mdx$/.test(name))
  .sort()
const storyboardNames = new Set(
  (await readdir(storyboardsRoot))
    .filter((name) => /^pcx-\d{3}\.md$/.test(name)),
)

const missingStoryboards = articleNames
  .filter((name) => !storyboardNames.has(name.replace(/\.mdx$/, '.md')))

const scanFiles = async (directory) => {
  const entries = await readdir(directory, { withFileTypes: true })
  const files = []
  for (const entry of entries) {
    const entryPath = path.join(directory, entry.name)
    if (entry.isDirectory()) {
      files.push(...await scanFiles(entryPath))
    } else {
      files.push(entryPath)
    }
  }
  return files
}

const contentFiles = await scanFiles(contentRoot)
const forbiddenFiles = []
for (const filePath of contentFiles) {
  const content = await readFile(filePath, 'utf8')
  if (forbiddenPatterns.some((pattern) => pattern.test(content))) {
    forbiddenFiles.push(path.relative(repositoryRoot, filePath))
  }
}

if (missingStoryboards.length > 0) {
  console.error(`缺少对应分镜 ${missingStoryboards.join(', ')}`)
  process.exitCode = 1
}

if (!existsSync(path.join(repositoryRoot, 'README.md'))) {
  console.error('缺少公开仓库 README.md')
  process.exitCode = 1
}

if (forbiddenFiles.length > 0) {
  console.error(`发现不应进入公开内容目录的模式 ${forbiddenFiles.join(', ')}`)
  process.exitCode = 1
}

if (process.exitCode) {
  process.exit(process.exitCode)
}

console.log(`通过内容检查 ${articleNames.length} 篇文章、${storyboardNames.size} 份分镜、${contentFiles.length} 个内容文件`)
