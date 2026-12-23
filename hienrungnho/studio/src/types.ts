export type Word = {w: string; s: number; e: number};
export type Line = {ai?: string; text: string; s: number; e: number; words: Word[]};
export type SceneData = {canh: string; start: number; end: number; lines: {ai?: string; text: string; start: number; end: number; words: {w: string; s: number; e: number}[]}[]; [k: string]: any};
export type Timeline = {id: string; so: number; ten: string; fps: number; total: number; nhac?: string; tiep_thi?: string; scenes: SceneData[]};
/** Props mỗi cảnh nhận: thời lượng (khung), các câu với mốc khung tính từ đầu cảnh. */
export type SceneProps = {dur: number; lines: Line[]; sc: SceneData; tl: Timeline};
