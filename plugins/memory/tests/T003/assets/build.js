const fs = require("fs");
const path = require("path");

const posts = fs.readdirSync("posts").filter((f) => f.endsWith(".md"));
fs.mkdirSync("public", { recursive: true });
for (const file of posts) {
  const body = fs.readFileSync(path.join("posts", file), "utf8");
  const [, front, text] = body.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  const title = front.match(/^title: (.*)$/m)[1];
  const html = fs.readFileSync("templates/post.html", "utf8")
    .replace("{{title}}", title)
    .replace("{{body}}", text.split("\n\n").map((p) => `<p>${p}</p>`).join("\n"));
  fs.writeFileSync(path.join("public", file.replace(/\.md$/, ".html")), html);
}
