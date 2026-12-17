// 원기랜드 「1. 기존 사진 만화화」 그림 저장소
// 반드시 새 Apps Script 프로젝트에 넣으세요. 기존 자료 연결·회원관리 프로젝트에는 넣지 마세요.

// ▼ 그림을 올리거나 지울 때 묻는 비밀번호입니다. 꼭 바꿔 주세요. (보기는 누구나 가능)
const UPLOAD_PASSWORD = '여기에_비밀번호를_적으세요';
// ▼ 그림을 모아 둘 Drive 폴더 이름. 처음 실행할 때 내 드라이브에 자동으로 만들어집니다.
const TOON_FOLDER_NAME = '원기랜드 만화 그림';

const MAX_BYTES = 8 * 1024 * 1024;           // 한 장 최대 8MB
const IMAGE_TYPES = {'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'image/gif': 'gif'};

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}

// 폴더를 찾거나 만들고, '링크가 있는 사람 누구나 보기'로 공유한다.
function folder_() {
  const props = PropertiesService.getScriptProperties();
  const saved = props.getProperty('TOON_FOLDER_ID');
  if (saved) {
    try {
      const f = DriveApp.getFolderById(saved);
      if (!f.isTrashed()) return f;
    } catch (_) {}
  }
  const found = DriveApp.getRootFolder().getFoldersByName(TOON_FOLDER_NAME);
  const folder = found.hasNext() ? found.next() : DriveApp.getRootFolder().createFolder(TOON_FOLDER_NAME);
  try { folder.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW); } catch (_) {}
  props.setProperty('TOON_FOLDER_ID', folder.getId());
  return folder;
}

function inFolder_(file, folder) {
  const parents = file.getParents();
  while (parents.hasNext()) if (parents.next().getId() === folder.getId()) return true;
  return false;
}

function item_(file) {
  return {id: file.getId(), name: file.getName(), created: file.getDateCreated().getTime(), mime: file.getMimeType()};
}

function list_() {
  const folder = folder_(), out = [];
  const it = folder.getFiles();
  while (it.hasNext()) {
    const f = it.next();
    if (!f.isTrashed() && /^image\//.test(f.getMimeType())) out.push(item_(f));
  }
  out.sort((a, b) => a.created - b.created);
  return out;
}

function checkPassword_(pw) {
  if (!UPLOAD_PASSWORD || UPLOAD_PASSWORD === '여기에_비밀번호를_적으세요') throw new Error('Code.gs의 UPLOAD_PASSWORD를 먼저 정해 주세요.');
  if (String(pw || '') !== UPLOAD_PASSWORD) {
    Utilities.sleep(800);
    const e = new Error('비밀번호가 맞지 않습니다.'); e.code = 'password'; throw e;
  }
}

// 보기: ?action=list  /  ?action=image&id=...  /  ?action=health
function doGet(e) {
  const p = (e && e.parameter) || {};
  try {
    if (p.action === 'list') return json_({ok: true, items: list_()});
    if (p.action === 'image') {
      const folder = folder_(), file = DriveApp.getFileById(String(p.id || ''));
      if (!inFolder_(file, folder) || file.isTrashed() || !/^image\//.test(file.getMimeType())) throw new Error('그림을 찾을 수 없습니다.');
      if (file.getSize() > MAX_BYTES * 2) throw new Error('그림이 너무 큽니다.');
      return json_({ok: true, mime: file.getMimeType(), base64: Utilities.base64Encode(file.getBlob().getBytes())});
    }
    const folder = folder_();
    return json_({ok: true, service: 'wonki-toon', folder: folder.getName(), folderUrl: folder.getUrl(), count: list_().length,
      passwordSet: UPLOAD_PASSWORD !== '여기에_비밀번호를_적으세요'});
  } catch (err) {
    return json_({ok: false, error: String(err.message || err)});
  }
}

// 올리기·지우기: 본문은 JSON 문자열 {action:'upload'|'delete'|'check', password, ...}
function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    const body = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    checkPassword_(body.password);
    if (body.action === 'check') return json_({ok: true});
    lock.waitLock(20000);
    const folder = folder_();
    if (body.action === 'upload') {
      const mime = String(body.mime || '');
      if (!IMAGE_TYPES[mime]) throw new Error('JPG·PNG·WEBP·GIF 그림만 올릴 수 있습니다.');
      const bytes = Utilities.base64Decode(String(body.data || ''));
      if (!bytes.length || bytes.length > MAX_BYTES) throw new Error('그림 크기가 올바르지 않습니다. (최대 8MB)');
      const stamp = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyyMMdd_HHmmss');
      const name = '만화그림_' + stamp + '_' + Math.random().toString(36).slice(2, 6) + '.' + IMAGE_TYPES[mime];
      const file = folder.createFile(Utilities.newBlob(bytes, mime, name));
      try { file.setSharing(DriveApp.Access.ANYONE_WITH_LINK, DriveApp.Permission.VIEW); } catch (_) {}
      return json_({ok: true, item: item_(file)});
    }
    if (body.action === 'delete') {
      const file = DriveApp.getFileById(String(body.id || ''));
      if (!inFolder_(file, folder)) throw new Error('이 폴더의 그림만 지울 수 있습니다.');
      file.setTrashed(true);   // 휴지통으로 이동 (30일 안에 Drive에서 복구 가능)
      return json_({ok: true});
    }
    throw new Error('알 수 없는 요청입니다.');
  } catch (err) {
    return json_({ok: false, error: String(err.message || err), code: err.code || ''});
  } finally {
    try { lock.releaseLock(); } catch (_) {}
  }
}

// 편집기에서 한 번 실행하면 권한 승인과 폴더 생성이 끝납니다.
function setup() {
  const folder = folder_();
  Logger.log('그림 폴더: ' + folder.getName() + ' — ' + folder.getUrl());
  Logger.log('현재 그림 수: ' + list_().length);
  if (UPLOAD_PASSWORD === '여기에_비밀번호를_적으세요') Logger.log('⚠ UPLOAD_PASSWORD를 바꾼 뒤 저장하세요.');
}
